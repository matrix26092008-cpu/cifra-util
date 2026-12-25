//! Información estática del equipo y API de energía.
use super::write::{guid_text, win};
use super::{guid, guid_str, luid_str, pw, wide};
use crate::change::POWER_SETTINGS;
use crate::model::*;
use crate::smbios;
use std::ffi::c_void;
use windows::core::{GUID, PCSTR};
use windows::Wdk::Graphics::Direct3D::*;
use windows::Win32::Foundation::{CloseHandle, HANDLE, LUID, WIN32_ERROR};
use windows::Win32::Graphics::Dxgi::*;
use windows::Win32::Security::{GetTokenInformation, TokenElevation, TOKEN_ELEVATION, TOKEN_QUERY};
use windows::Win32::System::LibraryLoader::{GetProcAddress, LoadLibraryExW, LOAD_LIBRARY_SEARCH_SYSTEM32};
use windows::Win32::System::Power::*;
use windows::Win32::System::SystemInformation::*;
use windows::Win32::System::Threading::{GetCurrentProcess, OpenProcessToken};
use winreg::enums::*;
use winreg::RegKey;

pub fn proc_address(dll: &str, name: &str) -> Option<unsafe extern "system" fn() -> isize> {
    let (d, n) = (wide(dll), format!("{name}\0"));
    unsafe {
        let m = LoadLibraryExW(pw(&d), None, LOAD_LIBRARY_SEARCH_SYSTEM32).ok()?;
        GetProcAddress(m, PCSTR(n.as_ptr()))
    }
}

pub fn is_elevated() -> bool {
    unsafe {
        let mut h = HANDLE::default();
        if OpenProcessToken(GetCurrentProcess(), TOKEN_QUERY, &mut h).is_err() {
            return false;
        }
        let (mut e, mut n) = (TOKEN_ELEVATION::default(), 0);
        let ok = GetTokenInformation(h, TokenElevation, Some(&mut e as *mut _ as *mut c_void), size_of::<TOKEN_ELEVATION>() as u32, &mut n);
        let _ = CloseHandle(h);
        ok.is_ok() && e.TokenIsElevated != 0
    }
}

pub fn hklm(path: &str) -> Option<RegKey> {
    RegKey::predef(HKEY_LOCAL_MACHINE).open_subkey_with_flags(path, KEY_READ).ok()
}

pub fn hardware() -> Hardware {
    let cv = hklm(r"SOFTWARE\Microsoft\Windows NT\CurrentVersion");
    let sv = |n: &str| cv.as_ref().and_then(|k| k.get_value::<String, _>(n).ok()).unwrap_or_default();
    let build: u32 = sv("CurrentBuildNumber").parse().unwrap_or(0);
    // ProductName sigue diciendo "Windows 10" en Windows 11.
    let name = if build >= 22000 { sv("ProductName").replace("Windows 10", "Windows 11") } else { sv("ProductName") };
    let bios = raw_smbios().map(|t| smbios::parse(&t)).unwrap_or_default();
    let mut board = bios.board;
    if board.is_empty() {
        if let Some(k) = hklm(r"HARDWARE\DESCRIPTION\System\BIOS") {
            board = ["BaseBoardManufacturer", "BaseBoardProduct"].iter().filter_map(|n| k.get_value::<String, _>(n).ok()).collect::<Vec<_>>().join(" ");
        }
    }
    let mut mem = MEMORYSTATUSEX { dwLength: size_of::<MEMORYSTATUSEX>() as u32, ..Default::default() };
    unsafe {
        let _ = GlobalMemoryStatusEx(&mut mem);
    }
    let installed: u64 = bios.modules.iter().map(|m| m.size_mb << 20).sum();
    Hardware {
        os: format!("{name} {} (compilación {build})", sv("DisplayVersion")),
        os_build: build,
        cpu: cpu(),
        gpus: gpus(),
        ram: Ram { total_bytes: installed.max(mem.ullTotalPhys), modules: bios.modules, slots: bios.slots },
        board,
        is_laptop: bios.is_laptop,
        elevated: is_elevated(),
        can_optimize: true,
    }
}

fn raw_smbios() -> Option<Vec<u8>> {
    unsafe {
        let sig = FIRMWARE_TABLE_PROVIDER(u32::from_be_bytes(*b"RSMB"));
        let n = GetSystemFirmwareTable(sig, 0, None);
        let mut b = vec![0u8; n as usize];
        let n = GetSystemFirmwareTable(sig, 0, Some(&mut b)) as usize;
        (n > 8 && n <= b.len()).then(|| b[8..n].to_vec())
    }
}

fn cpu() -> Cpu {
    let k = hklm(r"HARDWARE\DESCRIPTION\System\CentralProcessor\0");
    let s = |n: &str| k.as_ref().and_then(|k| k.get_value::<String, _>(n).ok()).unwrap_or_default().trim().to_string();
    let vendor = match s("VendorIdentifier").as_str() {
        "GenuineIntel" => "Intel".into(),
        "AuthenticAMD" => "AMD".into(),
        o => o.to_string(),
    };
    #[cfg(target_arch = "x86_64")]
    #[allow(unused_unsafe)]
    let max_mhz = unsafe {
        use std::arch::x86_64::__cpuid;
        (vendor == "Intel" && __cpuid(0).eax >= 0x16).then(|| __cpuid(0x16).ebx & 0xFFFF).filter(|m| *m > 0)
    };
    #[cfg(not(target_arch = "x86_64"))]
    let max_mhz = None;
    Cpu {
        vendor,
        model: s("ProcessorNameString"),
        cores: cores(),
        threads: std::thread::available_parallelism().map_or(0, |n| n.get() as u32),
        base_mhz: k.as_ref().and_then(|k| k.get_value("~MHz").ok()),
        max_mhz,
    }
}

fn cores() -> u32 {
    unsafe {
        let mut n = 0;
        let _ = GetLogicalProcessorInformationEx(RelationProcessorCore, None, &mut n);
        // u64 garantiza la alineación de las estructuras.
        let mut b = vec![0u64; (n as usize).div_ceil(8)];
        if n == 0 || GetLogicalProcessorInformationEx(RelationProcessorCore, Some(b.as_mut_ptr().cast()), &mut n).is_err() {
            return 0;
        }
        let (mut off, mut count) = (0usize, 0);
        while off < n as usize {
            let e = &*(b.as_ptr() as *const u8).add(off).cast::<SYSTEM_LOGICAL_PROCESSOR_INFORMATION_EX>();
            if e.Size == 0 {
                break;
            }
            off += e.Size as usize;
            count += 1;
        }
        count
    }
}

/// Consulta D3DKMT tipada. `T` debe ser la estructura que documenta el WDK para `ty`.
pub unsafe fn d3dkmt<T>(luid: LUID, ty: KMTQUERYADAPTERINFOTYPE, data: &mut T) -> bool {
    let mut o = D3DKMT_OPENADAPTERFROMLUID { AdapterLuid: luid, hAdapter: 0 };
    if D3DKMTOpenAdapterFromLuid(&mut o).0 != 0 {
        return false;
    }
    let mut q = D3DKMT_QUERYADAPTERINFO { hAdapter: o.hAdapter, Type: ty, pPrivateDriverData: data as *mut T as *mut c_void, PrivateDriverDataSize: size_of::<T>() as u32 };
    let ok = D3DKMTQueryAdapterInfo(&mut q).0 == 0;
    let _ = D3DKMTCloseAdapter(&D3DKMT_CLOSEADAPTER { hAdapter: o.hAdapter });
    ok
}

pub fn adapters() -> Vec<DXGI_ADAPTER_DESC1> {
    let mut v: Vec<DXGI_ADAPTER_DESC1> = vec![];
    unsafe {
        let Ok(f) = CreateDXGIFactory1::<IDXGIFactory1>() else { return v };
        let mut i = 0;
        while let Ok(a) = f.EnumAdapters1(i) {
            i += 1;
            let Ok(d) = a.GetDesc1() else { continue };
            if d.Flags & DXGI_ADAPTER_FLAG_SOFTWARE.0 as u32 == 0 {
                v.push(d);
            }
        }
    }
    v
}

fn gpus() -> Vec<Gpu> {
    let drivers = display_drivers();
    adapters()
        .into_iter()
        .map(|d| {
            let model = super::from_wide(&d.Description).trim().to_string();
            let mut caps = D3DKMT_WDDM_2_7_CAPS::default();
            let has = unsafe { d3dkmt(d.AdapterLuid, KMTQAITYPE_WDDM_2_7_CAPS, &mut caps) };
            // Bits: 0 = HwSchSupported, 1 = HwSchEnabled.
            let bits = unsafe { caps.Anonymous.Value };
            let drv = drivers.iter().find(|x| x.0 == model);
            Gpu {
                id: luid_str(d.AdapterLuid.HighPart, d.AdapterLuid.LowPart),
                vendor: match d.VendorId {
                    0x10DE => "NVIDIA",
                    0x1002 | 0x1022 => "AMD",
                    0x8086 => "Intel",
                    0x1414 => "Microsoft",
                    _ => "Desconocido",
                }
                .into(),
                integrated: is_integrated(d.VendorId, &model, d.DedicatedVideoMemory as u64),
                model,
                vram_bytes: d.DedicatedVideoMemory as u64,
                shared_bytes: d.SharedSystemMemory as u64,
                driver_version: drv.map(|x| x.1.clone()),
                driver_date: drv.map(|x| x.2.clone()),
                hags_supported: has.then_some(bits & 1 != 0),
                hags_enabled: has.then_some(bits & 2 != 0),
            }
        })
        .collect()
}

/// Las iGPU no tienen memoria propia: Windows declara una reserva pequeña.
fn is_integrated(vendor: u32, model: &str, dedicated: u64) -> bool {
    match vendor {
        0x10DE => false,
        0x8086 => !(model.contains("Arc") && dedicated >= 3 << 30),
        _ => dedicated <= 2 << 30 && !model.contains(" RX ") && !model.contains(" Pro W"),
    }
}

fn display_drivers() -> Vec<(String, String, String)> {
    let Some(class) = hklm(r"SYSTEM\CurrentControlSet\Control\Class\{4d36e968-e325-11ce-bfc1-08002be10318}") else { return vec![] };
    class
        .enum_keys()
        .flatten()
        .filter_map(|k| {
            let k = class.open_subkey_with_flags(k, KEY_READ).ok()?;
            Some((k.get_value("DriverDesc").ok()?, k.get_value("DriverVersion").ok()?, k.get_value("DriverDate").ok()?))
        })
        .collect()
}

// ---------- Energía

pub fn active_scheme() -> Option<String> {
    unsafe {
        let mut p: *mut GUID = std::ptr::null_mut();
        if PowerGetActiveScheme(None, &mut p).0 != 0 {
            return None;
        }
        let s = guid_text(p);
        let _ = windows::Win32::Foundation::LocalFree(Some(windows::Win32::Foundation::HLOCAL(p.cast())));
        s
    }
}

type GetMode = unsafe extern "system" fn(*mut GUID) -> u32;
type SetMode = unsafe extern "system" fn(*const GUID) -> u32;

pub fn power_mode() -> Option<String> {
    let f: GetMode = unsafe { std::mem::transmute(proc_address("powrprof.dll", "PowerGetUserConfiguredACPowerMode")?) };
    let mut g = GUID::zeroed();
    (unsafe { f(&mut g) } == 0).then(|| guid_str(&g))
}

pub fn set_power_mode(g: &GUID) -> R<()> {
    let f: SetMode = unsafe {
        std::mem::transmute(proc_address("powrprof.dll", "PowerSetUserConfiguredACPowerMode").ok_or("El modo de energía no está disponible en esta versión de Windows")?)
    };
    win("Modo de energía", WIN32_ERROR(unsafe { f(g) }))
}

pub fn power() -> PowerFacts {
    let mut schemes = vec![];
    for i in 0..64 {
        unsafe {
            let (mut g, mut n) = (GUID::zeroed(), size_of::<GUID>() as u32);
            if PowerEnumerate(None, None, None, ACCESS_SCHEME, i, Some(&mut g as *mut _ as *mut u8), &mut n).0 != 0 {
                break;
            }
            let mut b = [0u16; 256];
            let mut n = 512;
            let ok = PowerReadFriendlyName(None, Some(&g), None, None, Some(b.as_mut_ptr().cast()), &mut n).0 == 0;
            schemes.push((guid_str(&g), if ok { super::from_wide(&b) } else { String::new() }));
        }
    }
    let active = active_scheme();
    let settings = active
        .as_ref()
        .and_then(|a| guid(a).ok())
        .map(|a| {
            POWER_SETTINGS
                .iter()
                .filter(|(s, x, _)| {
                    let (s, x, mut v) = (guid(s).unwrap(), guid(x).unwrap(), 0u32);
                    unsafe { PowerReadACValueIndex(None, Some(&a), Some(&s), Some(&x), &mut v).0 == 0 }
                })
                .map(|(s, x, _)| (s.to_string(), x.to_string()))
                .collect()
        })
        .unwrap_or_default();
    PowerFacts { active, schemes, mode_supported: power_mode().is_some() && proc_address("powrprof.dll", "PowerSetUserConfiguredACPowerMode").is_some(), settings }
}

pub fn on_battery() -> bool {
    let mut s = SYSTEM_POWER_STATUS::default();
    unsafe { GetSystemPowerStatus(&mut s) }.is_ok() && s.ACLineStatus == 0
}
