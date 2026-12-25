//! Implementación Windows 10/11 x64.
mod display;
pub mod etw;
mod net;
mod perf;
mod procs;
mod reg;
mod sys;
mod write;

pub use write::run_elevated_payload;

use super::*;
use crate::change::{Target, Val};
use ::windows::core::{GUID, PCWSTR};

pub struct Windows;

impl Windows {
    pub fn new() -> Self {
        Windows
    }
}

/// Cadena UTF-16 terminada en cero, viva mientras viva el Vec.
pub(crate) fn wide(s: &str) -> Vec<u16> {
    s.encode_utf16().chain([0]).collect()
}
pub(crate) fn pw(v: &[u16]) -> PCWSTR {
    PCWSTR(v.as_ptr())
}
pub(crate) fn from_wide(b: &[u16]) -> String {
    String::from_utf16_lossy(&b[..b.iter().position(|c| *c == 0).unwrap_or(b.len())])
}
pub(crate) fn guid(s: &str) -> R<GUID> {
    let h = s.trim_matches(['{', '}']).replace('-', "");
    (h.len() == 32).then(|| u128::from_str_radix(&h, 16).ok()).flatten().map(GUID::from_u128).ok_or_else(|| format!("GUID no válido: {s}"))
}
pub(crate) fn guid_str(g: &GUID) -> String {
    format!("{g:?}").to_lowercase()
}
pub(crate) fn luid_str(high: i32, low: u32) -> String {
    format!("0x{high:08x}_0x{low:08x}")
}

impl Backend for Windows {
    fn read(&self, t: &Target) -> R<Val> {
        write::read(t)
    }
    fn write(&self, b: &[(Target, Val)]) -> R<()> {
        write::write(b)
    }
}

impl Platform for Windows {
    fn hardware(&self) -> Hardware {
        sys::hardware()
    }
    fn sampler(&self) -> Box<dyn Sampler> {
        Box::new(perf::WinSampler::new())
    }
    fn network(&self) -> Network {
        net::network()
    }
    fn icmp(&self, ip: Ipv4Addr, timeout: Duration) -> Option<f64> {
        net::icmp(ip, timeout)
    }
    fn processes(&self) -> Vec<Process> {
        procs::list()
    }
    fn power(&self) -> PowerFacts {
        sys::power()
    }
    fn displays(&self) -> Displays {
        display::list()
    }
    fn preview_mode(&self, device: &str, mode: Option<Mode>) -> R<()> {
        display::set(device, mode, false)
    }
    fn startup(&self) -> Vec<StartupItem> {
        reg::startup()
    }
    fn games(&self) -> Vec<Game> {
        reg::games()
    }
    fn tools(&self) -> Vec<Tool> {
        reg::tools()
    }
    fn close(&self, pid: u32, started: u64, force: bool) -> R<()> {
        procs::close(pid, started, force)
    }
    fn eco_on(&self, p: &Process) -> Option<EcoState> {
        procs::eco_on(p)
    }
    fn eco_restore(&self, s: &EcoState) {
        procs::eco_restore(s)
    }
    fn fps(&self) -> R<Box<dyn FpsMeter>> {
        Ok(Box::new(etw::Etw::start()?))
    }
    fn restart_as_admin(&self) -> R<()> {
        write::shell_execute("runas", &write::own_exe()?, "", false).map(|_| ())
    }
    fn open_url(&self, url: &str) -> R<()> {
        write::shell_execute("open", url, "", false).map(|_| ())
    }
}
