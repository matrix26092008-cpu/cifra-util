//! Datos del registro: inicio automático, bibliotecas de juegos y herramientas instaladas.
use super::sys::hklm;
use crate::change::STARTUP;
use crate::games;
use crate::model::*;
use std::path::PathBuf;
use winreg::enums::*;
use winreg::RegKey;

fn hkcu(path: &str) -> Option<RegKey> {
    RegKey::predef(HKEY_CURRENT_USER).open_subkey_with_flags(path, KEY_READ).ok()
}

const RUN: &str = r"Software\Microsoft\Windows\CurrentVersion\Run";
const RUN32: &str = r"Software\WOW6432Node\Microsoft\Windows\CurrentVersion\Run";

/// Bit 0 del primer byte a 1 = deshabilitado, igual que el Administrador de tareas.
fn enabled(k: Option<&RegKey>, name: &str) -> bool {
    k.and_then(|k| k.get_raw_value(name).ok()).and_then(|v| v.bytes.first().copied()).is_none_or(|b| b & 1 == 0)
}

pub fn startup() -> Vec<StartupItem> {
    let mut v = vec![];
    for (machine, path, sub) in [(false, RUN, "Run"), (true, RUN, "Run"), (true, RUN32, "Run32")] {
        let open = if machine { hklm } else { hkcu };
        let approved = open(&format!(r"{STARTUP}\{sub}"));
        let Some(k) = open(path) else { continue };
        for (name, _) in k.enum_values().flatten().filter(|(n, _)| !n.is_empty()) {
            v.push(StartupItem {
                id: format!("{}|{sub}|{name}", if machine { "HKLM" } else { "HKCU" }),
                command: k.get_value(&name).unwrap_or_default(),
                scope: if machine { "Todos los usuarios" } else { "Tu usuario" }.into(),
                enabled: enabled(approved.as_ref(), &name),
                needs_admin: machine,
                name,
            });
        }
    }
    for (machine, var) in [(false, "APPDATA"), (true, "ProgramData")] {
        let Ok(base) = std::env::var(var) else { continue };
        let approved = (if machine { hklm } else { hkcu })(&format!(r"{STARTUP}\StartupFolder"));
        let dir = PathBuf::from(base).join(r"Microsoft\Windows\Start Menu\Programs\Startup");
        for f in std::fs::read_dir(dir).into_iter().flatten().flatten() {
            let name = f.file_name().to_string_lossy().into_owned();
            if name.eq_ignore_ascii_case("desktop.ini") {
                continue;
            }
            v.push(StartupItem {
                id: format!("{}|StartupFolder|{name}", if machine { "HKLM" } else { "HKCU" }),
                command: f.path().to_string_lossy().into(),
                scope: if machine { "Todos los usuarios" } else { "Tu usuario" }.into(),
                enabled: enabled(approved.as_ref(), &name),
                needs_admin: machine,
                name,
            });
        }
    }
    v.sort_by_key(|i| i.name.to_lowercase());
    v
}

pub fn games() -> Vec<Game> {
    let mut v = vec![];
    let steam = hkcu(r"Software\Valve\Steam")
        .and_then(|k| k.get_value::<String, _>("SteamPath").ok())
        .or_else(|| hklm(r"SOFTWARE\WOW6432Node\Valve\Steam").and_then(|k| k.get_value("InstallPath").ok()));
    if let Some(p) = steam {
        v.extend(games::steam(p.as_ref()));
    }
    if let Ok(pd) = std::env::var("ProgramData") {
        let pd = PathBuf::from(pd);
        v.extend(games::epic(&pd.join(r"Epic\EpicGamesLauncher\Data\Manifests")));
        v.extend(games::riot(&pd.join(r"Riot Games\Metadata")));
    }
    if let Some(k) = hklm(r"SOFTWARE\WOW6432Node\GOG.com\Games") {
        for id in k.enum_keys().flatten() {
            let Ok(g) = k.open_subkey_with_flags(&id, KEY_READ) else { continue };
            // Los DLC declaran de qué juego dependen.
            if g.get_value::<String, _>("dependsOn").is_ok_and(|d| !d.is_empty()) {
                continue;
            }
            if let (Ok(name), Ok(path)) = (g.get_value("gameName"), g.get_value("path")) {
                v.push(Game { id: format!("gog:{id}"), name, source: "GOG".into(), path });
            }
        }
    }
    v.sort_by(|a, b| games::norm(&a.path).cmp(&games::norm(&b.path)));
    v.dedup_by(|a, b| games::norm(&a.path) == games::norm(&b.path));
    v.sort_by_key(|g| g.name.to_lowercase());
    v
}

const TOOLS: [(&str, &str, &str, &[&str]); 7] = [
    ("nvidia", "NVIDIA App", "Controladores, G-SYNC y ajuste automático de GPU NVIDIA", &["NVIDIA App", "NVIDIA GeForce Experience"]),
    ("adrenalin", "AMD Software: Adrenalin", "Controladores, FreeSync y ajuste de GPU Radeon", &["AMD Software", "AMD Settings"]),
    ("intelgfx", "Intel Graphics Software", "Controladores y ajuste de GPU Intel Arc", &["Intel(R) Graphics Software", "Intel® Graphics Software", "Intel(R) Graphics Command Center", "Intel® Arc"]),
    ("ryzenmaster", "AMD Ryzen Master", "Overclock oficial de procesadores Ryzen", &["AMD Ryzen Master", "Ryzen Master"]),
    ("xtu", "Intel Extreme Tuning Utility", "Overclock oficial de procesadores Intel desbloqueados", &["Intel(R) Extreme Tuning Utility", "Intel® Extreme Tuning Utility"]),
    ("afterburner", "MSI Afterburner", "Curvas de ventilador y ajuste de GPU de cualquier marca", &["MSI Afterburner"]),
    ("lhm", "LibreHardwareMonitor", "Temperatura y consumo exactos de la CPU", &["LibreHardwareMonitor", "Libre Hardware Monitor"]),
];

pub fn tools() -> Vec<Tool> {
    const UN: &str = r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall";
    let mut installed: Vec<(String, Option<String>)> = vec![];
    for k in [hklm(UN), hklm(r"SOFTWARE\WOW6432Node\Microsoft\Windows\CurrentVersion\Uninstall"), hkcu(UN)].into_iter().flatten() {
        for s in k.enum_keys().flatten() {
            if let Ok(s) = k.open_subkey_with_flags(s, KEY_READ) {
                if let Ok(n) = s.get_value::<String, _>("DisplayName") {
                    installed.push((n, s.get_value("DisplayVersion").ok()));
                }
            }
        }
    }
    TOOLS
        .iter()
        .map(|(id, name, purpose, keys)| {
            let hit = installed.iter().find(|(n, _)| keys.iter().any(|k| n.starts_with(k)));
            Tool { id: id.to_string(), name: name.to_string(), purpose: purpose.to_string(), installed: hit.is_some(), version: hit.and_then(|h| h.1.clone()) }
        })
        .collect()
}
