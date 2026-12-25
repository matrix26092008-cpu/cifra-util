//! Implementación mínima para Linux/macOS: solo lectura, sin optimizaciones.
use super::*;
use crate::change::{Target, Val};
use std::sync::Mutex;
use sysinfo::{Components, Networks, ProcessesToUpdate, System};

pub struct Generic(Mutex<System>);

impl Generic {
    pub fn new() -> Self {
        Generic(Mutex::new(System::new_all()))
    }
}

impl Backend for Generic {
    fn read(&self, _: &Target) -> R<Val> {
        Err(NO.into())
    }
    fn write(&self, _: &[(Target, Val)]) -> R<()> {
        Err(NO.into())
    }
}

struct GenericSampler(System, Components);

impl Sampler for GenericSampler {
    fn sample(&mut self) -> Metrics {
        self.0.refresh_cpu_all();
        self.0.refresh_memory();
        self.1.refresh(false);
        let temp = self
            .1
            .iter()
            .filter(|c| ["Tctl", "Package id 0", "CPU"].iter().any(|n| c.label().contains(n)))
            .find_map(|c| c.temperature())
            .map(f64::from);
        Metrics {
            ts: now(),
            cpu: CpuMetrics {
                usage: Some(self.0.global_cpu_usage() as f64),
                mhz: self.0.cpus().iter().map(|c| c.frequency()).max().filter(|f| *f > 0).map(|f| f as f64),
                temp,
                temp_source: temp.map(|_| "hwmon".into()),
                ..Default::default()
            },
            ram_used: self.0.used_memory(),
            ram_total: self.0.total_memory(),
            ..Default::default()
        }
    }
}

impl Platform for Generic {
    fn hardware(&self) -> Hardware {
        let s = self.0.lock().unwrap();
        let c = s.cpus().first();
        Hardware {
            os: System::long_os_version().unwrap_or_default(),
            cpu: Cpu {
                vendor: c.map(|c| c.vendor_id().to_string()).unwrap_or_default(),
                model: c.map(|c| c.brand().to_string()).unwrap_or_default(),
                cores: System::physical_core_count().unwrap_or(0) as u32,
                threads: s.cpus().len() as u32,
                ..Default::default()
            },
            ram: Ram { total_bytes: s.total_memory(), ..Default::default() },
            ..Default::default()
        }
    }
    fn sampler(&self) -> Box<dyn Sampler> {
        Box::new(GenericSampler(System::new(), Components::new_with_refreshed_list()))
    }
    fn network(&self) -> Network {
        let route = std::fs::read_to_string("/proc/net/route").unwrap_or_default();
        let def = route.lines().map(|l| l.split_whitespace().collect::<Vec<_>>()).find(|c| c.len() > 2 && c[1] == "00000000");
        let Some(def) = def else { return Network::default() };
        let name = def[0].to_string();
        let nets = Networks::new_with_refreshed_list();
        let resolv = std::fs::read_to_string("/etc/resolv.conf").unwrap_or_default();
        Network {
            connected: true,
            kind: if std::path::Path::new(&format!("/sys/class/net/{name}/wireless")).exists() { "wifi" } else { "ethernet" }.into(),
            adapter: name.clone(),
            ipv4: nets.get(&name).and_then(|n| n.ip_networks().iter().find(|i| i.addr.is_ipv4()).map(|i| i.addr.to_string())),
            gateway: u32::from_str_radix(def[2], 16).ok().map(|g| Ipv4Addr::from(g.to_le_bytes()).to_string()),
            dns: resolv.lines().filter_map(|l| l.strip_prefix("nameserver ")).map(|s| s.trim().to_string()).collect(),
            link_mbps: std::fs::read_to_string(format!("/sys/class/net/{name}/speed")).ok().and_then(|s| s.trim().parse().ok()).filter(|v| *v > 0.0),
            name,
            ..Default::default()
        }
    }
    fn processes(&self) -> Vec<Process> {
        let mut s = self.0.lock().unwrap();
        s.refresh_processes(ProcessesToUpdate::All, true);
        s.processes()
            .values()
            .filter(|p| p.thread_kind().is_none())
            .map(|p| Process {
                pid: p.pid().as_u32(),
                parent: p.parent().map_or(0, |p| p.as_u32()),
                name: p.name().to_string_lossy().into(),
                path: p.exe().map(|e| e.to_string_lossy().into()),
                mem: p.memory(),
                protected: Some("Solo lectura en este sistema".into()),
                started: p.start_time(),
                cpu_time: p.accumulated_cpu_time() * 10_000,
                ..Default::default()
            })
            .collect()
    }
}
