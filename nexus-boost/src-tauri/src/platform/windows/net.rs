//! Adaptador activo, WiFi (API WLAN) y ping ICMP.
use super::sys::hklm;
use super::write::TCPIP4;
use super::guid;
use crate::change::NET_CLASS;
use crate::model::*;
use std::ffi::c_void;
use std::net::{IpAddr, Ipv4Addr, Ipv6Addr};
use std::time::{Duration, Instant};
use windows::core::GUID;
use windows::Win32::Foundation::HANDLE;
use windows::Win32::NetworkManagement::IpHelper::*;
use windows::Win32::NetworkManagement::Ndis::IfOperStatusUp;
use windows::Win32::NetworkManagement::WiFi::*;
use windows::Win32::Networking::WinSock::*;
use winreg::enums::KEY_READ;

pub fn icmp(ip: Ipv4Addr, timeout: Duration) -> Option<f64> {
    unsafe {
        let h = IcmpCreateFile().ok()?;
        let data = [0x4Eu8; 32];
        let mut reply = [0u64; 32];
        let t = Instant::now();
        let n = IcmpSendEcho(h, u32::from_ne_bytes(ip.octets()), data.as_ptr().cast(), 32, None, reply.as_mut_ptr().cast(), 256, timeout.as_millis() as u32);
        // RoundTripTime solo tiene resolución de 1 ms: se usa el reloj de alta precisión.
        let ms = t.elapsed().as_secs_f64() * 1000.0;
        let _ = IcmpCloseHandle(h);
        let r = &*(reply.as_ptr() as *const ICMP_ECHO_REPLY);
        (n > 0 && r.Status == 0).then_some(ms)
    }
}

unsafe fn ip_of(a: &SOCKET_ADDRESS) -> Option<IpAddr> {
    let sa = a.lpSockaddr;
    if sa.is_null() {
        return None;
    }
    match (*sa).sa_family {
        AF_INET => Some(IpAddr::V4(Ipv4Addr::from((*sa.cast::<SOCKADDR_IN>()).sin_addr.S_un.S_addr.to_ne_bytes()))),
        AF_INET6 => Some(IpAddr::V6(Ipv6Addr::from((*sa.cast::<SOCKADDR_IN6>()).sin6_addr.u.Byte))),
        _ => None,
    }
}

const ETHERNET: u32 = 6;
const WIFI: u32 = 71;

pub fn network() -> Network {
    let mut out = Network::default();
    unsafe {
        let mut best = 0;
        GetBestInterface(u32::from_ne_bytes([1, 1, 1, 1]), &mut best);
        let mut size = 32_768u32;
        let mut buf: Vec<u64> = vec![];
        for _ in 0..4 {
            buf = vec![0; (size as usize).div_ceil(8)];
            let r = GetAdaptersAddresses(AF_UNSPEC.0 as u32, GAA_FLAG_INCLUDE_GATEWAYS, None, Some(buf.as_mut_ptr().cast()), &mut size);
            if r == 0 {
                break;
            }
            buf.clear();
            if r != 111 {
                break; // Solo ERROR_BUFFER_OVERFLOW se reintenta con más memoria.
            }
        }
        if buf.is_empty() {
            return out;
        }
        let mut p = buf.as_ptr() as *const IP_ADAPTER_ADDRESSES_LH;
        while !p.is_null() {
            let a = &*p;
            p = a.Next;
            let index = a.Anonymous1.Anonymous.IfIndex;
            let desc = a.Description.to_string().unwrap_or_default();
            let guid_s = a.AdapterName.to_string().unwrap_or_default();
            if a.IfType == ETHERNET && index != best {
                // Puerto físico: su controlador cuelga del bus PCI o USB.
                out.ethernet_available |= driver(&guid_s).is_some_and(|d| d.physical);
            }
            if index != best || best == 0 {
                continue;
            }
            out.connected = a.OperStatus == IfOperStatusUp;
            out.name = a.FriendlyName.to_string().unwrap_or_default();
            out.adapter = desc;
            out.kind = match a.IfType {
                WIFI => "wifi",
                ETHERNET => "ethernet",
                _ => "other",
            }
            .into();
            out.link_mbps = (a.ReceiveLinkSpeed > 0 && a.ReceiveLinkSpeed < u64::MAX).then_some(a.ReceiveLinkSpeed as f64 / 1e6);
            let mut u = a.FirstUnicastAddress;
            while !u.is_null() {
                if let Some(IpAddr::V4(v)) = ip_of(&(*u).Address) {
                    out.ipv4.get_or_insert(v.to_string());
                }
                u = (*u).Next;
            }
            let mut g = a.FirstGatewayAddress;
            while !g.is_null() {
                if let Some(IpAddr::V4(v)) = ip_of(&(*g).Address) {
                    out.gateway.get_or_insert(v.to_string());
                }
                g = (*g).Next;
            }
            let mut d = a.FirstDnsServerAddress;
            while !d.is_null() {
                if let Some(ip) = ip_of(&(*d).Address) {
                    // fec0:: son direcciones de relleno que Windows añade cuando no hay DNS IPv6.
                    if !ip.to_string().starts_with("fec0:") {
                        out.has_ipv6_dns |= ip.is_ipv6();
                        out.dns.push(ip.to_string());
                    }
                }
                d = (*d).Next;
            }
            out.dns_is_manual = hklm(&format!(r"{TCPIP4}\{guid_s}"))
                .and_then(|k| k.get_value::<String, _>("NameServer").ok())
                .is_some_and(|s| !s.trim().is_empty());
            if let Some(d) = driver(&guid_s) {
                out.manufacturer = d.provider;
                out.driver_version = d.version;
                out.driver_date = d.date;
                out.eee = d.eee;
                out.class_key = Some(d.key);
            }
            if out.kind == "wifi" {
                out.wifi = guid(&guid_s).ok().and_then(|g| wifi(&g));
            }
            out.iface_guid = guid_s;
        }
    }
    out
}

struct Driver {
    key: String,
    provider: Option<String>,
    version: Option<String>,
    date: Option<String>,
    eee: Option<String>,
    physical: bool,
}

fn driver(guid: &str) -> Option<Driver> {
    let class = hklm(NET_CLASS)?;
    class.enum_keys().flatten().find_map(|key| {
        let k = class.open_subkey_with_flags(&key, KEY_READ).ok()?;
        let s = |n: &str| k.get_value::<String, _>(n).ok();
        if !s("NetCfgInstanceId")?.eq_ignore_ascii_case(guid) {
            return None;
        }
        let dev = s("DeviceInstanceID").unwrap_or_default().to_uppercase();
        Some(Driver {
            provider: s("ProviderName"),
            version: s("DriverVersion"),
            date: s("DriverDate"),
            eee: s("*EEE"),
            physical: dev.starts_with("PCI\\") || dev.starts_with("USB\\"),
            key,
        })
    })
}

/// Canal y banda a partir de la frecuencia central en MHz.
pub fn channel(mhz: u32) -> Option<(u32, &'static str)> {
    Some(match mhz {
        2484 => (14, "2,4 GHz"),
        2412..=2472 => ((mhz - 2407) / 5, "2,4 GHz"),
        5955..=7115 => ((mhz - 5950) / 5, "6 GHz"),
        5160..=5885 => ((mhz - 5000) / 5, "5 GHz"),
        _ => return None,
    })
}

unsafe fn query<T: Copy>(h: HANDLE, g: &GUID, op: WLAN_INTF_OPCODE) -> Result<T, u32> {
    let (mut n, mut p) = (0, std::ptr::null_mut::<c_void>());
    let r = WlanQueryInterface(h, g, op, None, &mut n, &mut p, None);
    if r != 0 || p.is_null() || (n as usize) < size_of::<T>() {
        return Err(r);
    }
    let v = p.cast::<T>().read_unaligned();
    WlanFreeMemory(p);
    Ok(v)
}

fn wifi(g: &GUID) -> Option<Wifi> {
    unsafe {
        let (mut ver, mut h) = (0, HANDLE::default());
        if WlanOpenHandle(2, None, &mut ver, &mut h) != 0 {
            return None;
        }
        let mut w = Wifi::default();
        let mut bssid = None;
        match query::<WLAN_CONNECTION_ATTRIBUTES>(h, g, wlan_intf_opcode_current_connection) {
            Ok(c) => {
                let a = c.wlanAssociationAttributes;
                w.signal_pct = a.wlanSignalQuality;
                w.ssid = Some(String::from_utf8_lossy(&a.dot11Ssid.ucSSID[..(a.dot11Ssid.uSSIDLength as usize).min(32)]).into_owned());
                w.standard = match a.dot11PhyType.0 {
                    4 => Some("WiFi 802.11a"),
                    6 => Some("WiFi 802.11g"),
                    7 => Some("WiFi 4 (802.11n)"),
                    8 => Some("WiFi 5 (802.11ac)"),
                    10 => Some("WiFi 6/6E (802.11ax)"),
                    11 => Some("WiFi 7 (802.11be)"),
                    _ => None,
                }
                .map(String::from);
                bssid = Some(a.dot11Bssid);
            }
            // Windows 11 24H2 protege estos datos con el permiso de ubicación.
            Err(5) => w.note = Some("Windows oculta los datos WiFi: activa Configuración > Privacidad > Ubicación para aplicaciones de escritorio.".into()),
            Err(_) => {
                WlanCloseHandle(h, None);
                return None;
            }
        }
        w.rssi = query::<i32>(h, g, wlan_intf_opcode_rssi).ok().filter(|r| (-120..0).contains(r));
        if w.signal_pct == 0 {
            // Conversión que documenta Microsoft: -100 dBm = 0 %, -50 dBm = 100 %.
            w.signal_pct = w.rssi.map_or(0, |r| (2 * (r + 100)).clamp(0, 100) as u32);
        }
        w.channel = query::<u32>(h, g, wlan_intf_opcode_channel_number).ok().filter(|c| *c > 0);
        let mut list: *mut WLAN_BSS_LIST = std::ptr::null_mut();
        if WlanGetNetworkBssList(h, g, None, dot11_BSS_type_any, false, None, &mut list) == 0 && !list.is_null() {
            let n = (*list).dwNumberOfItems as usize;
            let items = std::slice::from_raw_parts(std::ptr::addr_of!((*list).wlanBssEntries).cast::<WLAN_BSS_ENTRY>(), n);
            if let Some(me) = items.iter().find(|b| Some(b.dot11Bssid) == bssid) {
                if let Some((ch, band)) = channel(me.ulChCenterFrequency / 1000) {
                    w.channel = Some(ch);
                    w.band = Some(band.into());
                    // En 2,4 GHz un canal de 20 MHz invade ±4 canales; en 5/6 GHz se compara el canal primario.
                    let reach = if ch <= 14 && band.starts_with('2') { 20 } else { 0 };
                    let f = me.ulChCenterFrequency / 1000;
                    w.overlapping = Some(items.iter().filter(|b| Some(b.dot11Bssid) != bssid && (b.ulChCenterFrequency / 1000).abs_diff(f) <= reach).count() as u32);
                }
            }
            WlanFreeMemory(list.cast());
        }
        WlanCloseHandle(h, None);
        Some(w)
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn canales() {
        assert_eq!(channel(2437), Some((6, "2,4 GHz")));
        assert_eq!(channel(5180), Some((36, "5 GHz")));
        assert_eq!(channel(5975), Some((5, "6 GHz")));
        assert_eq!(channel(900), None);
    }
}
