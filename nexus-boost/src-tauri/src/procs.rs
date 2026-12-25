//! Clasificación de procesos: qué no se puede cerrar y qué se puede ralentizar con seguridad.
use crate::model::Process;

const SECURITY: [&str; 16] = [
    "msmpeng", "nissrv", "mpdefendercoreservice", "securityhealth", "avast", "avg", "mbam", "ekrn", "bdservicehost", "vgc", "vgtray",
    "easyanticheat", "beservice", "faceit", "avp", "smartscreen",
];
const SYSTEM: [&str; 18] = [
    "system", "registry", "smss.exe", "csrss.exe", "wininit.exe", "winlogon.exe", "services.exe", "lsass.exe", "svchost.exe",
    "dwm.exe", "explorer.exe", "fontdrvhost.exe", "audiodg.exe", "sihost.exe", "ctfmon.exe", "taskhostw.exe", "conhost.exe",
    "memory compression",
];

/// Motivo por el que un proceso está protegido, o None.
pub fn protection(p: &Process, own_pid: u32, windir: &str) -> Option<String> {
    let name = p.name.to_lowercase();
    let r = if p.pid <= 4 || p.critical || SYSTEM.contains(&name.as_str()) {
        "Proceso esencial de Windows"
    } else if p.pid == own_pid || p.parent == own_pid {
        "Es NEXUS BOOST"
    } else if SECURITY.iter().any(|s| name.starts_with(s)) {
        "Software de seguridad o antitrampas"
    } else if p.session0 {
        "Servicio del sistema"
    } else {
        match &p.path {
            None => "Protegido por el sistema (ruta no accesible)",
            Some(x) if !windir.is_empty() && x.to_lowercase().starts_with(&windir.to_lowercase()) => "Componente de Windows",
            _ => return None,
        }
    };
    Some(r.into())
}

/// Aplicaciones que la mayoría quiere fluidas mientras juega (voz, streaming, música, overlays).
pub const DEFAULT_KEEP: [&str; 12] = [
    "discord.exe", "obs64.exe", "ts3client_win64.exe", "teamspeak.exe", "spotify.exe", "steam.exe", "steamwebhelper.exe",
    "msiafterburner.exe", "rtss.exe", "nvcontainer.exe", "streamlabs obs.exe", "vesktop.exe",
];

/// Procesos a los que un perfil puede aplicar EcoQoS mientras se juega.
pub fn eco_candidates<'a>(procs: &'a [Process], game_pid: Option<u32>, game_dir: Option<&str>, keep: &[String]) -> Vec<&'a Process> {
    procs
        .iter()
        .filter(|p| p.protected.is_none() && Some(p.pid) != game_pid && Some(p.parent) != game_pid)
        .filter(|p| !keep.iter().any(|k| k.eq_ignore_ascii_case(&p.name)))
        .filter(|p| {
            let path = crate::games::norm(p.path.as_deref().unwrap_or(""));
            game_dir.is_none_or(|d| !path.starts_with(&crate::games::norm(d)))
        })
        .collect()
}

#[cfg(test)]
mod tests {
    use super::*;
    fn p(pid: u32, name: &str, path: Option<&str>) -> Process {
        Process { pid, name: name.into(), path: path.map(String::from), ..Default::default() }
    }
    #[test]
    fn protege_lo_esencial() {
        let w = r"C:\Windows";
        assert!(protection(&p(4, "System", None), 9, w).is_some());
        assert!(protection(&p(50, "lsass.exe", Some(r"C:\x\lsass.exe")), 9, w).is_some());
        assert!(protection(&p(50, "notepad.exe", Some(r"c:\windows\notepad.exe")), 9, w).is_some());
        assert!(protection(&p(50, "MsMpEng.exe", Some(r"C:\P\MsMpEng.exe")), 9, w).is_some());
        assert!(protection(&p(9, "nexus-boost.exe", Some(r"C:\P\n.exe")), 9, w).is_some());
        assert!(protection(&p(50, "x.exe", None), 9, w).is_some());
        assert!(protection(&Process { critical: true, ..p(50, "x.exe", Some(r"C:\P\x.exe")) }, 9, w).is_some());
        assert!(protection(&p(50, "chrome.exe", Some(r"C:\Program Files\chrome.exe")), 9, w).is_none());
    }
    #[test]
    fn eco_respeta_juego_y_lista() {
        let mut v = vec![p(1, "game.exe", Some(r"D:\g\game.exe")), p(2, "helper.exe", Some(r"D:\g\helper.exe")), p(3, "Discord.exe", Some("C:\\d")), p(5, "chrome.exe", Some("C:\\c")), p(6, "svc.exe", Some("C:\\s"))];
        v[4].protected = Some("x".into());
        let r = eco_candidates(&v, Some(1), Some(r"D:\g"), &["discord.exe".into()]);
        assert_eq!(r.iter().map(|p| p.pid).collect::<Vec<_>>(), vec![5]);
    }
}
