//! Modelo de "cambio": qué se toca, con qué valor, y la lista blanca que limita
//! todo lo que la aplicación (y su proceso elevado) puede escribir.
use crate::model::Mode;
use serde::{Deserialize, Serialize};

#[derive(Clone, Copy, Debug, PartialEq, Eq, Hash, Serialize, Deserialize)]
pub enum Hive {
    Hkcu,
    Hklm,
}

#[derive(Clone, Debug, PartialEq, Eq, Hash, Serialize, Deserialize)]
#[serde(tag = "t", rename_all = "camelCase")]
pub enum Target {
    Reg { hive: Hive, path: String, name: String },
    PowerScheme,
    PowerMode,
    PowerSetting { scheme: String, sub: String, setting: String },
    Dns { iface: String, ipv6: bool },
    Display { device: String },
    /// Un campo de la cadena DirectXUserGlobalSettings ("Clave=1;Otra=0;").
    DxUser { key: String },
}

#[derive(Clone, Debug, PartialEq, Eq, Serialize, Deserialize)]
#[serde(tag = "k", content = "v", rename_all = "camelCase")]
pub enum Val {
    Absent,
    U32(u32),
    Str(String),
    Bin(Vec<u8>),
    Mode(Mode),
}

#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
pub struct Change {
    pub target: Target,
    pub value: Val,
    /// Valores que ya equivalen al deseado (p. ej. "ausente" cuando el valor por defecto ya es bueno).
    #[serde(default)]
    pub also_ok: Vec<Val>,
    /// Valor original conocido de antemano (cambio de modo ya previsualizado).
    #[serde(default)]
    pub original: Option<Val>,
}

impl Change {
    pub fn new(target: Target, value: Val) -> Self {
        Change { target, value, also_ok: vec![], original: None }
    }
    pub fn ok_if(mut self, v: Val) -> Self {
        self.also_ok.push(v);
        self
    }
    pub fn satisfied_by(&self, v: &Val) -> bool {
        *v == self.value || self.also_ok.contains(v)
    }
}

pub fn reg(hive: Hive, path: &str, name: &str) -> Target {
    Target::Reg { hive, path: path.into(), name: name.into() }
}

pub const GAMEBAR: &str = r"Software\Microsoft\GameBar";
pub const GAMEDVR: &str = r"Software\Microsoft\Windows\CurrentVersion\GameDVR";
pub const GFX_DRIVERS: &str = r"SYSTEM\CurrentControlSet\Control\GraphicsDrivers";
pub const NET_CLASS: &str = r"SYSTEM\CurrentControlSet\Control\Class\{4d36e972-e325-11ce-bfc1-08002be10318}";
pub const QOS: &str = r"SOFTWARE\Policies\Microsoft\Windows\QoS";
pub const TCPIP_QOS: &str = r"SYSTEM\CurrentControlSet\Services\Tcpip\QoS";
pub const STARTUP: &str = r"Software\Microsoft\Windows\CurrentVersion\Explorer\StartupApproved";

pub const SUB_PCIE: &str = "501a4d13-42af-4429-9fd1-a8218c268e20";
pub const SET_ASPM: &str = "ee12f906-d277-404b-b6da-e5fa1a576df5";
pub const SUB_WIFI: &str = "19cbb8fa-5279-450e-9fac-8a3d5fedd0c1";
pub const SET_WIFI: &str = "12bbebe6-58d6-4636-95bb-3217ef867c1a";
pub const SUB_USB: &str = "2a737441-1930-4402-8d77-b2bebba308a3";
pub const SET_USB: &str = "48e6b7a6-50f5-4782-a5d4-53bb8f07e226";

pub const POWER_SETTINGS: [(&str, &str, u32); 3] = [(SUB_PCIE, SET_ASPM, 2), (SUB_WIFI, SET_WIFI, 3), (SUB_USB, SET_USB, 1)];

pub fn is_guid(s: &str) -> bool {
    let s = s.trim_start_matches('{').trim_end_matches('}');
    s.len() == 36
        && s.char_indices().all(|(i, c)| if [8, 13, 18, 23].contains(&i) { c == '-' } else { c.is_ascii_hexdigit() })
}

/// Lista de servidores DNS separada por comas; vacía = automático (DHCP).
pub fn valid_dns(s: &str, ipv6: bool) -> bool {
    s.is_empty()
        || s.split([',', ' ']).filter(|p| !p.is_empty()).all(|p| match p.parse::<std::net::IpAddr>() {
            Ok(ip) => ip.is_ipv6() == ipv6 && !ip.is_unspecified() && !ip.is_multicast(),
            Err(_) => false,
        })
}

/// Rechaza cualquier escritura que no pertenezca al conjunto cerrado de ajustes documentados.
/// Se comprueba en el proceso normal y, otra vez, dentro del proceso elevado.
pub fn validate(target: &Target, value: &Val) -> Result<(), String> {
    let bit = |v: &Val| matches!(v, Val::Absent | Val::U32(0 | 1));
    let ok = match target {
        Target::Reg { hive: Hive::Hkcu, path, name } if path == GAMEBAR => name == "AutoGameModeEnabled" && bit(value),
        Target::Reg { hive: Hive::Hkcu, path, name } if path == GAMEDVR => name == "HistoricalCaptureEnabled" && bit(value),
        Target::Reg { hive: Hive::Hklm, path, name } if path == GFX_DRIVERS => {
            name == "HwSchMode" && matches!(value, Val::Absent | Val::U32(1 | 2))
        }
        Target::Reg { hive: Hive::Hklm, path, name } if path == TCPIP_QOS => {
            name == "Do not use NLA" && matches!(value, Val::Absent) || matches!(value, Val::Str(s) if s == "1" || s == "0")
                && name == "Do not use NLA"
        }
        Target::Reg { hive: Hive::Hklm, path, name } if path.starts_with(NET_CLASS) => {
            let key = path[NET_CLASS.len()..].strip_prefix('\\').unwrap_or("");
            key.len() == 4
                && key.bytes().all(|b| b.is_ascii_digit())
                && name == "*EEE"
                && matches!(value, Val::Str(s) if s.len() == 1 && s.as_bytes()[0].is_ascii_digit())
        }
        Target::Reg { hive: Hive::Hklm, path, name } if path.starts_with(QOS) => {
            let key = path[QOS.len()..].strip_prefix(r"\NexusBoost-").unwrap_or("");
            !key.is_empty()
                && key.chars().all(|c| c.is_ascii_alphanumeric() || "-_".contains(c))
                && QOS_FIELDS.iter().any(|(n, v)| {
                    n == name
                        && match value {
                            Val::Absent => true,
                            Val::Str(s) if *n == "Application Name" => valid_exe_name(s),
                            Val::Str(s) => s == v,
                            _ => false,
                        }
                })
        }
        Target::Reg { path, name, .. } if path.starts_with(STARTUP) => {
            [r"\Run", r"\Run32", r"\StartupFolder"].contains(&&path[STARTUP.len()..])
                && !name.is_empty()
                && matches!(value, Val::Absent | Val::Bin(_))
                && !matches!(value, Val::Bin(b) if b.len() != 12)
        }
        Target::Reg { .. } => false,
        Target::PowerScheme | Target::PowerMode => matches!(value, Val::Str(g) if is_guid(g)),
        Target::PowerSetting { scheme, sub, setting } => {
            is_guid(scheme)
                && POWER_SETTINGS.iter().any(|(s, x, max)| s == sub && x == setting && matches!(value, Val::U32(v) if v <= max))
        }
        Target::Dns { iface, ipv6 } => is_guid(iface) && matches!(value, Val::Str(s) if valid_dns(s, *ipv6)),
        Target::Display { device } => {
            device.starts_with(r"\\.\DISPLAY") && matches!(value, Val::Mode(m) if m.w >= 640 && m.h >= 480 && (24..=1000).contains(&m.hz))
        }
        Target::DxUser { key } => {
            ["SwapEffectUpgradeEnable", "VRROptimizeEnable"].contains(&key.as_str())
                && (matches!(value, Val::Absent) || matches!(value, Val::Str(s) if s == "0" || s == "1"))
        }
    };
    ok.then_some(()).ok_or_else(|| format!("Cambio rechazado por la lista blanca de seguridad: {target:?} = {value:?}"))
}

pub fn valid_exe_name(s: &str) -> bool {
    s.len() > 4 && s.len() < 200 && s.to_lowercase().ends_with(".exe") && !s.contains(['\\', '/', ':', '*', '?', '"', '<', '>', '|'])
}

/// Directiva de QoS basada en políticas (equivale a New-NetQosPolicy): DSCP 46 (EF) para UDP.
pub const QOS_FIELDS: [(&str, &str); 11] = [
    ("Version", "1.0"),
    ("Application Name", ""),
    ("Protocol", "UDP"),
    ("Local Port", "*"),
    ("Local IP", "*"),
    ("Local IP Prefix Length", "*"),
    ("Remote Port", "*"),
    ("Remote IP", "*"),
    ("Remote IP Prefix Length", "*"),
    ("DSCP Value", "46"),
    ("Throttle Rate", "-1"),
];

pub fn qos_changes(exe: &str) -> Result<Vec<Change>, String> {
    if !valid_exe_name(exe) {
        return Err("Nombre de ejecutable no válido".into());
    }
    let key: String = exe.chars().map(|c| if c.is_ascii_alphanumeric() { c } else { '_' }).collect();
    let mut v: Vec<Change> = QOS_FIELDS
        .iter()
        .map(|(n, d)| {
            let val = if *n == "Application Name" { exe } else { d };
            Change::new(reg(Hive::Hklm, &format!(r"{QOS}\NexusBoost-{key}"), n), Val::Str(val.into()))
        })
        .collect();
    // Sin esto Windows ignora el marcado DSCP en equipos que no están en un dominio.
    v.push(Change::new(reg(Hive::Hklm, TCPIP_QOS, "Do not use NLA"), Val::Str("1".into())));
    Ok(v)
}

pub fn needs_admin(t: &Target) -> bool {
    matches!(t, Target::Reg { hive: Hive::Hklm, .. } | Target::Dns { .. })
}

pub fn hex_encode(b: &[u8]) -> String {
    b.iter().map(|x| format!("{x:02x}")).collect()
}

pub fn hex_decode(s: &str) -> Option<Vec<u8>> {
    if !s.is_ascii() || s.len() % 2 != 0 {
        return None;
    }
    (0..s.len()).step_by(2).map(|i| u8::from_str_radix(&s[i..i + 2], 16).ok()).collect()
}

/// Sustituye un campo de una cadena "A=1;B=0;" sin alterar los demás.
pub fn dx_set(current: &str, key: &str, value: Option<&str>) -> String {
    let mut out: Vec<String> = current
        .split(';')
        .filter(|p| !p.trim().is_empty() && p.split('=').next().map(str::trim) != Some(key))
        .map(String::from)
        .collect();
    if let Some(v) = value {
        out.push(format!("{key}={v}"));
    }
    out.iter().map(|p| format!("{p};")).collect()
}

pub fn dx_get(current: &str, key: &str) -> Val {
    current
        .split(';')
        .filter_map(|p| p.split_once('='))
        .find(|(k, _)| k.trim() == key)
        .map_or(Val::Absent, |(_, v)| Val::Str(v.trim().into()))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn lista_blanca() {
        let hk = Hive::Hklm;
        assert!(validate(&reg(hk, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run", "x"), &Val::Str("evil.exe".into())).is_err());
        assert!(validate(&reg(hk, GFX_DRIVERS, "HwSchMode"), &Val::U32(2)).is_ok());
        assert!(validate(&reg(hk, GFX_DRIVERS, "TdrDelay"), &Val::U32(2)).is_err());
        assert!(validate(&reg(hk, GFX_DRIVERS, "HwSchMode"), &Val::U32(9)).is_err());
        assert!(validate(&reg(hk, &format!(r"{NET_CLASS}\0001"), "*EEE"), &Val::Str("0".into())).is_ok());
        assert!(validate(&reg(hk, &format!(r"{NET_CLASS}\0001\..\x"), "*EEE"), &Val::Str("0".into())).is_err());
        assert!(validate(&reg(hk, &format!(r"{NET_CLASS}\0001"), "NetworkAddress"), &Val::Str("0".into())).is_err());
        assert!(validate(&reg(hk, TCPIP_QOS, "Otro"), &Val::Str("1".into())).is_err());
        assert!(validate(&reg(Hive::Hkcu, &format!(r"{STARTUP}\Run"), "App"), &Val::Bin(vec![0; 12])).is_ok());
        assert!(validate(&reg(Hive::Hkcu, &format!(r"{STARTUP}\Run"), "App"), &Val::Bin(vec![0; 13])).is_err());
        let ps = |v| validate(&Target::PowerSetting { scheme: SUB_USB.into(), sub: SUB_WIFI.into(), setting: SET_WIFI.into() }, &Val::U32(v));
        assert!(ps(0).is_ok() && ps(4).is_err());
        assert!(validate(&Target::Display { device: r"\\.\DISPLAY1".into() }, &Val::Mode(Mode { w: 1920, h: 1080, hz: 5000 })).is_err());
    }
    #[test]
    fn dns() {
        assert!(valid_dns("1.1.1.1,1.0.0.1", false) && valid_dns("", true) && valid_dns("2606:4700:4700::1111", true));
        assert!(!valid_dns("1.1.1.1; rm", false) && !valid_dns("2606:4700:4700::1111", false) && !valid_dns("0.0.0.0", false));
    }
    #[test]
    fn qos_solo_acepta_nombres_seguros() {
        for c in qos_changes("cs2.exe").unwrap() {
            validate(&c.target, &c.value).unwrap();
            validate(&c.target, &Val::Absent).unwrap();
        }
        assert!(qos_changes(r"..\cs2.exe").is_err());
        assert!(qos_changes("*.exe").is_err());
    }
    #[test]
    fn dx_conserva_otros_campos() {
        let s = "VRROptimizeEnable=0;AutoHDREnable=1;";
        let n = dx_set(s, "VRROptimizeEnable", Some("1"));
        assert_eq!(dx_get(&n, "AutoHDREnable"), Val::Str("1".into()));
        assert_eq!(dx_get(&n, "VRROptimizeEnable"), Val::Str("1".into()));
        assert_eq!(dx_set(&n, "VRROptimizeEnable", None), "AutoHDREnable=1;");
        assert_eq!(dx_set("", "X", None), "");
    }
    #[test]
    fn hex() {
        assert_eq!(hex_decode(&hex_encode(b"\x00\xffz")).unwrap(), b"\x00\xffz");
        assert!(hex_decode("abc").is_none() && hex_decode("zz").is_none() && hex_decode("ñññ").is_none());
    }
}
