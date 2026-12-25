//! Lectura y escritura de cada `Target`, y elevación puntual mediante UAC.
use super::{display, guid, guid_str, pw, sys, wide};
use crate::change::{self, dx_get, dx_set, hex_decode, hex_encode, needs_admin, validate, Hive, Target, Val};
use crate::model::R;
use windows::core::{GUID, HRESULT, PWSTR};
use windows::Win32::Foundation::{CloseHandle, ERROR_CANCELLED, ERROR_SUCCESS, WAIT_OBJECT_0, WIN32_ERROR};
use windows::Win32::NetworkManagement::IpHelper::*;
use windows::Win32::System::Power::*;
use windows::Win32::System::Threading::{GetExitCodeProcess, WaitForSingleObject};
use windows::Win32::UI::Shell::{ShellExecuteExW, SEE_MASK_NOASYNC, SEE_MASK_NOCLOSEPROCESS, SHELLEXECUTEINFOW};
use windows::Win32::UI::WindowsAndMessaging::{SW_HIDE, SW_SHOWNORMAL};
use winreg::enums::*;
use winreg::{RegKey, RegValue};

const DX_PATH: &str = r"Software\Microsoft\DirectX\UserGpuPreferences";
const DX_NAME: &str = "DirectXUserGlobalSettings";
pub const TCPIP4: &str = r"SYSTEM\CurrentControlSet\Services\Tcpip\Parameters\Interfaces";
pub const TCPIP6: &str = r"SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters\Interfaces";

pub fn win(ctx: &str, e: WIN32_ERROR) -> R<()> {
    if e == ERROR_SUCCESS {
        Ok(())
    } else {
        Err(format!("{ctx}: {}", windows::core::Error::from(HRESULT::from_win32(e.0)).message()))
    }
}

fn root(h: Hive) -> RegKey {
    RegKey::predef(match h {
        Hive::Hkcu => HKEY_CURRENT_USER,
        Hive::Hklm => HKEY_LOCAL_MACHINE,
    })
}

fn missing(e: &std::io::Error) -> bool {
    e.kind() == std::io::ErrorKind::NotFound
}

fn reg_read(h: Hive, path: &str, name: &str) -> R<Val> {
    let key = match root(h).open_subkey_with_flags(path, KEY_READ) {
        Ok(k) => k,
        Err(e) if missing(&e) => return Ok(Val::Absent),
        Err(e) => return Err(format!("Registro {path}: {e}")),
    };
    match key.get_raw_value(name) {
        Err(e) if missing(&e) => Ok(Val::Absent),
        Err(e) => Err(format!("Registro {path}\\{name}: {e}")),
        Ok(RegValue { bytes, vtype }) => Ok(match vtype {
            REG_DWORD if bytes.len() == 4 => Val::U32(u32::from_le_bytes(bytes[..4].try_into().unwrap())),
            REG_SZ => Val::Str(key.get_value(name).map_err(|e| e.to_string())?),
            _ => Val::Bin(bytes),
        }),
    }
}

fn reg_write(h: Hive, path: &str, name: &str, v: &Val) -> R<()> {
    let err = |e: std::io::Error| format!("Registro {path}\\{name}: {e}");
    if *v == Val::Absent {
        let key = match root(h).open_subkey_with_flags(path, KEY_SET_VALUE | KEY_READ) {
            Ok(k) => k,
            Err(e) if missing(&e) => return Ok(()),
            Err(e) => return Err(err(e)),
        };
        match key.delete_value(name) {
            Err(e) if !missing(&e) => return Err(err(e)),
            _ => {}
        }
        // Una directiva QoS vacía no debe quedar atrás.
        if path.starts_with(change::QOS) && key.enum_values().next().is_none() {
            drop(key);
            let _ = root(h).delete_subkey(path);
        }
        return Ok(());
    }
    let (key, _) = root(h).create_subkey_with_flags(path, KEY_SET_VALUE).map_err(err)?;
    match v {
        Val::U32(n) => key.set_value(name, n),
        Val::Str(s) => key.set_value(name, s),
        Val::Bin(b) => key.set_raw_value(name, &RegValue { bytes: b.clone(), vtype: REG_BINARY }),
        _ => return Err("Tipo de valor no admitido".into()),
    }
    .map_err(err)
}

fn dns_path(iface: &str, ipv6: bool) -> String {
    format!(r"{}\{{{}}}", if ipv6 { TCPIP6 } else { TCPIP4 }, iface.trim_matches(['{', '}']))
}

pub fn read(t: &Target) -> R<Val> {
    match t {
        Target::Reg { hive, path, name } => reg_read(*hive, path, name),
        Target::PowerScheme => sys::active_scheme().map(Val::Str).ok_or_else(|| "No se pudo leer el plan de energía".into()),
        Target::PowerMode => sys::power_mode().map(Val::Str).ok_or_else(|| "El modo de energía no está disponible".into()),
        Target::PowerSetting { scheme, sub, setting } => {
            let mut v = 0u32;
            let (g, s, x) = (guid(scheme)?, guid(sub)?, guid(setting)?);
            win("Ajuste de energía", unsafe { PowerReadACValueIndex(None, Some(&g), Some(&s), Some(&x), &mut v) })?;
            Ok(Val::U32(v))
        }
        // Un valor ausente o vacío significa lo mismo: DNS automático.
        Target::Dns { iface, ipv6 } => Ok(match reg_read(Hive::Hklm, &dns_path(iface, *ipv6), "NameServer")? {
            Val::Str(s) => Val::Str(s.split([',', ' ']).filter(|p| !p.is_empty()).collect::<Vec<_>>().join(",")),
            _ => Val::Str(String::new()),
        }),
        Target::Display { device } => display::current(device).map(Val::Mode).ok_or_else(|| "Monitor no conectado".into()),
        Target::DxUser { key } => Ok(match reg_read(Hive::Hkcu, DX_PATH, DX_NAME)? {
            Val::Str(s) => dx_get(&s, key),
            _ => Val::Absent,
        }),
    }
}

fn write_one(t: &Target, v: &Val) -> R<()> {
    validate(t, v)?;
    match (t, v) {
        (Target::Reg { hive, path, name }, v) => reg_write(*hive, path, name, v),
        (Target::PowerScheme, Val::Str(s)) => {
            let g = guid(s)?;
            win("Plan de energía", unsafe { PowerSetActiveScheme(None, Some(&g)) })
        }
        (Target::PowerMode, Val::Str(s)) => sys::set_power_mode(&guid(s)?),
        (Target::PowerSetting { scheme, sub, setting }, Val::U32(n)) => {
            let (g, s, x) = (guid(scheme)?, guid(sub)?, guid(setting)?);
            win("Ajuste de energía", unsafe { PowerWriteACValueIndex(None, &g, Some(&s), Some(&x), *n) })?;
            // El valor solo entra en vigor al volver a activar el plan.
            if sys::active_scheme().as_deref() == Some(scheme.as_str()) {
                win("Plan de energía", unsafe { PowerSetActiveScheme(None, Some(&g)) })?;
            }
            Ok(())
        }
        (Target::Dns { iface, ipv6 }, Val::Str(s)) => set_dns(&guid(iface)?, *ipv6, s),
        (Target::Display { device }, Val::Mode(m)) => display::set(device, Some(*m), true),
        (Target::DxUser { key }, v) => {
            let cur = match reg_read(Hive::Hkcu, DX_PATH, DX_NAME)? {
                Val::Str(s) => s,
                _ => String::new(),
            };
            let new = dx_set(&cur, key, if let Val::Str(s) = v { Some(s) } else { None });
            reg_write(Hive::Hkcu, DX_PATH, DX_NAME, &if new.is_empty() { Val::Absent } else { Val::Str(new) })
        }
        _ => Err("Combinación de ajuste y valor no válida".into()),
    }
}

fn set_dns(iface: &GUID, ipv6: bool, servers: &str) -> R<()> {
    // Se resuelve en ejecución: la función no existe antes de Windows 10 2004.
    type F = unsafe extern "system" fn(GUID, *const DNS_INTERFACE_SETTINGS) -> u32;
    let f = sys::proc_address("iphlpapi.dll", "SetInterfaceDnsSettings")
        .ok_or("Cambiar el DNS requiere Windows 10 2004 o posterior")?;
    let f: F = unsafe { std::mem::transmute(f) };
    let mut ns = wide(servers);
    let s = DNS_INTERFACE_SETTINGS {
        Version: DNS_INTERFACE_SETTINGS_VERSION1,
        Flags: (DNS_SETTING_NAMESERVER | if ipv6 { DNS_SETTING_IPV6 } else { 0 }) as u64,
        NameServer: PWSTR(ns.as_mut_ptr()),
        ..Default::default()
    };
    win("DNS", WIN32_ERROR(unsafe { f(*iface, &s) }))
}

pub fn write(batch: &[(Target, Val)]) -> R<()> {
    for (t, v) in batch {
        validate(t, v)?;
    }
    let elevated = sys::is_elevated();
    let (admin, user): (Vec<_>, Vec<_>) = batch.iter().cloned().partition(|(t, _)| needs_admin(t) && !elevated);
    // Primero lo que puede cancelar el usuario: si rechaza el UAC no se ha tocado nada.
    if !admin.is_empty() {
        elevate(&admin)?;
    }
    user.iter().try_for_each(|(t, v)| write_one(t, v))
}

pub fn own_exe() -> R<String> {
    std::env::current_exe().map(|p| p.to_string_lossy().into_owned()).map_err(|e| e.to_string())
}

fn elevate(batch: &[(Target, Val)]) -> R<()> {
    let payload = hex_encode(&serde_json::to_vec(batch).map_err(|e| e.to_string())?);
    if payload.len() > 30_000 {
        return Err("Demasiados cambios en un solo lote".into());
    }
    match shell_execute("runas", &own_exe()?, &format!("--nexus-elevated {payload}"), true)? {
        0 => Ok(()),
        c => Err(format!("El proceso con permisos de administrador falló (código {c})")),
    }
}

/// Lanza un programa o URL. Con `wait` espera y devuelve su código de salida.
pub fn shell_execute(verb: &str, file: &str, params: &str, wait: bool) -> R<u32> {
    let (verb, file, params) = (wide(verb), wide(file), wide(params));
    let mut i = SHELLEXECUTEINFOW {
        cbSize: size_of::<SHELLEXECUTEINFOW>() as u32,
        fMask: SEE_MASK_NOASYNC | if wait { SEE_MASK_NOCLOSEPROCESS } else { Default::default() },
        lpVerb: pw(&verb),
        lpFile: pw(&file),
        lpParameters: pw(&params),
        nShow: if wait { SW_HIDE.0 } else { SW_SHOWNORMAL.0 },
        ..Default::default()
    };
    unsafe {
        ShellExecuteExW(&mut i).map_err(|e| {
            if e.code() == HRESULT::from_win32(ERROR_CANCELLED.0) {
                "Permiso de administrador cancelado: no se ha cambiado nada".to_string()
            } else {
                format!("No se pudo ejecutar: {}", e.message())
            }
        })?;
        if !wait || i.hProcess.is_invalid() {
            return Ok(0);
        }
        let mut code = 1;
        let done = WaitForSingleObject(i.hProcess, 60_000) == WAIT_OBJECT_0;
        let r = GetExitCodeProcess(i.hProcess, &mut code);
        let _ = CloseHandle(i.hProcess);
        if !done {
            return Err("El proceso con permisos de administrador no respondió".into());
        }
        r.map_err(|e| e.message())?;
        Ok(code)
    }
}

/// Punto de entrada del proceso elevado. No confía en quien lo llama: solo admite
/// cambios de máquina que superen la lista blanca, y los revisa todos antes de escribir.
pub fn run_elevated_payload(hex: &str) -> i32 {
    let Some(batch) = hex_decode(hex).and_then(|b| serde_json::from_slice::<Vec<(Target, Val)>>(&b).ok()) else { return 2 };
    if batch.iter().any(|(t, v)| !needs_admin(t) || validate(t, v).is_err()) {
        return 3;
    }
    for (i, (t, v)) in batch.iter().enumerate() {
        if write_one(t, v).is_err() {
            return 10 + i as i32;
        }
    }
    0
}

pub(super) fn guid_text(g: *const GUID) -> Option<String> {
    (!g.is_null()).then(|| guid_str(unsafe { &*g }))
}
