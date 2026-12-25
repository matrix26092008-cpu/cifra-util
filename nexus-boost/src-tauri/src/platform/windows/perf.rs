//! Métricas en tiempo real: PDH, D3DKMT (los mismos datos que el Administrador de tareas),
//! NVML para NVIDIA y LibreHardwareMonitor si el usuario lo tiene abierto.
use super::sys::{adapters, d3dkmt, hklm, on_battery};
use super::{luid_str, pw, wide};
use crate::model::*;
use crate::platform::Sampler;
use nvml_wrapper::bitmasks::device::ThrottleReasons;
use nvml_wrapper::enum_wrappers::device::{Clock, TemperatureSensor};
use nvml_wrapper::Nvml;
use std::collections::HashMap;
use std::sync::{Arc, Mutex, Weak};
use std::time::{Duration, Instant};
use windows::Wdk::Graphics::Direct3D::*;
use windows::Win32::Foundation::LUID;
use windows::Win32::System::Performance::*;
use windows::Win32::System::SystemInformation::{GlobalMemoryStatusEx, MEMORYSTATUSEX};

const MORE_DATA: u32 = 0x800007D2;
/// Doble precisión (0x200) sin recortar a 100 (PDH_FMT_NOCAP100 = 0x8000 en pdh.h).
const FMT: PDH_FMT = PDH_FMT(PDH_FMT_DOUBLE.0 | 0x8000);

pub struct Pdh {
    q: PDH_HQUERY,
    c: HashMap<&'static str, PDH_HCOUNTER>,
}
// El manejador solo se usa desde el hilo que posee el muestreador.
unsafe impl Send for Pdh {}

impl Pdh {
    pub fn new(paths: &[&'static str]) -> Pdh {
        let mut p = Pdh { q: PDH_HQUERY::default(), c: HashMap::new() };
        unsafe {
            if PdhOpenQueryW(None, 0, &mut p.q) != 0 {
                return p;
            }
            for path in paths {
                let (w, mut c) = (wide(path), PDH_HCOUNTER::default());
                if PdhAddEnglishCounterW(p.q, pw(&w), 0, &mut c) == 0 {
                    p.c.insert(path, c);
                }
            }
            PdhCollectQueryData(p.q);
        }
        p
    }
    pub fn collect(&self) {
        if !self.c.is_empty() {
            unsafe { PdhCollectQueryData(self.q) };
        }
    }
    pub fn one(&self, path: &str) -> Option<f64> {
        let mut v = PDH_FMT_COUNTERVALUE::default();
        unsafe {
            let r = PdhGetFormattedCounterValue(*self.c.get(path)?, FMT, None, &mut v);
            (r == 0 && v.CStatus <= 1).then(|| v.Anonymous.doubleValue)
        }
    }
    pub fn many(&self, path: &str) -> Vec<(String, f64)> {
        let Some(c) = self.c.get(path) else { return vec![] };
        unsafe {
            let (mut size, mut n) = (0u32, 0u32);
            if PdhGetFormattedCounterArrayW(*c, FMT, &mut size, &mut n, None) != MORE_DATA {
                return vec![];
            }
            let mut b = vec![0u64; (size as usize).div_ceil(8)];
            if PdhGetFormattedCounterArrayW(*c, FMT, &mut size, &mut n, Some(b.as_mut_ptr().cast())) != 0 {
                return vec![];
            }
            std::slice::from_raw_parts(b.as_ptr().cast::<PDH_FMT_COUNTERVALUE_ITEM_W>(), n as usize)
                .iter()
                .filter(|i| i.FmtValue.CStatus <= 1)
                .filter_map(|i| Some((i.szName.to_string().ok()?, i.FmtValue.Anonymous.doubleValue)))
                .collect()
        }
    }
}
impl Drop for Pdh {
    fn drop(&mut self) {
        unsafe { PdhCloseQuery(self.q) };
    }
}

const CPU_UTIL: &str = r"\Processor Information(_Total)\% Processor Utility";
const CPU_TIME: &str = r"\Processor Information(_Total)\% Processor Time";
const CPU_PERF: &str = r"\Processor Information(_Total)\% Processor Performance";
const CPU_LIMIT: &str = r"\Processor Information(_Total)\% Performance Limit";
const THERMAL: &str = r"\Thermal Zone Information(*)\High Precision Temperature";
const ENERGY: &str = r"\Energy Meter(*)\Power";
const GPU_ENGINE: &str = r"\GPU Engine(*)\Utilization Percentage";
const GPU_MEM: &str = r"\GPU Adapter Memory(*)\Dedicated Usage";
const GPU_SHARED: &str = r"\GPU Adapter Memory(*)\Shared Usage";

pub struct WinSampler {
    pdh: Pdh,
    base_mhz: Option<f64>,
    gpus: Vec<(String, LUID, bool, String)>,
    nvml: Option<Nvml>,
    lhm: Arc<Mutex<Option<(Instant, Lhm)>>>,
}

impl WinSampler {
    pub fn new() -> Self {
        let base = hklm(r"HARDWARE\DESCRIPTION\System\CentralProcessor\0").and_then(|k| k.get_value::<u32, _>("~MHz").ok());
        let lhm = Arc::new(Mutex::new(None));
        watch_lhm(Arc::downgrade(&lhm));
        WinSampler {
            pdh: Pdh::new(&[CPU_UTIL, CPU_TIME, CPU_PERF, CPU_LIMIT, THERMAL, ENERGY, GPU_ENGINE, GPU_MEM, GPU_SHARED]),
            base_mhz: base.map(f64::from),
            gpus: adapters()
                .iter()
                .map(|d| (luid_str(d.AdapterLuid.HighPart, d.AdapterLuid.LowPart), d.AdapterLuid, d.VendorId == 0x10DE, super::from_wide(&d.Description).trim().into()))
                .collect(),
            nvml: Nvml::init().ok(),
            lhm,
        }
    }
}

impl Sampler for WinSampler {
    fn sample(&mut self) -> Metrics {
        self.pdh.collect();
        let p = &self.pdh;
        let lhm = self.lhm.lock().unwrap_or_else(|e| e.into_inner()).as_ref().filter(|(t, _)| t.elapsed() < Duration::from_secs(10)).map(|(_, l)| l.clone());
        let acpi = p
            .many(THERMAL)
            .into_iter()
            .map(|(_, v)| v / 10.0 - 273.15)
            // Muchas placas publican un valor fijo de 27,85 °C que no es una medida.
            .filter(|c| (1.0..125.0).contains(c) && (c - 27.85).abs() > 0.15)
            .max_by(f64::total_cmp);
        let (temp, src) = match (lhm.as_ref().and_then(|l| l.cpu_temp), acpi) {
            (Some(t), _) => (Some(t), Some("LibreHardwareMonitor")),
            (None, Some(t)) => (Some(t), Some("Zona térmica ACPI (orientativa)")),
            _ => (None, None),
        };
        let rapl = p.many(ENERGY).into_iter().find(|(n, _)| n.to_uppercase().contains("PACKAGE") && n.to_uppercase().ends_with("PKG")).map(|(_, mw)| mw / 1000.0);
        let limit = p.one(CPU_LIMIT).filter(|v| *v > 0.0);
        let mut mem = MEMORYSTATUSEX { dwLength: size_of::<MEMORYSTATUSEX>() as u32, ..Default::default() };
        unsafe {
            let _ = GlobalMemoryStatusEx(&mut mem);
        }
        let (engines, vram, shared) = (p.many(GPU_ENGINE), p.many(GPU_MEM), p.many(GPU_SHARED));
        Metrics {
            ts: now(),
            cpu: CpuMetrics {
                usage: p.one(CPU_UTIL).or_else(|| p.one(CPU_TIME)).map(|v| v.clamp(0.0, 100.0)),
                mhz: self.base_mhz.zip(p.one(CPU_PERF)).map(|(b, x)| b * x / 100.0).filter(|v| *v > 0.0),
                temp,
                temp_source: src.map(String::from),
                power_w: lhm.as_ref().and_then(|l| l.cpu_power).or(rapl).filter(|w| *w > 0.0 && *w < 1000.0),
                limit_pct: limit,
                throttling: limit.map(|l| l < 99.0),
            },
            gpus: self.gpus.iter().map(|g| gpu(g, &engines, &vram, &shared, self.nvml.as_ref())).collect(),
            ram_used: mem.ullTotalPhys - mem.ullAvailPhys,
            ram_total: mem.ullTotalPhys,
            on_battery: on_battery(),
            ..Default::default()
        }
    }
}

/// Uso de GPU como lo calcula Windows: suma por motor y se toma el motor más ocupado.
fn engine_usage(engines: &[(String, f64)], id: &str) -> Option<f64> {
    let mut by: HashMap<String, f64> = HashMap::new();
    for (n, v) in engines {
        let n = n.to_lowercase();
        if let Some(i) = n.find(&format!("luid_{id}")) {
            *by.entry(n[i..].to_string()).or_default() += v;
        }
    }
    by.into_values().max_by(f64::total_cmp).map(|v| v.clamp(0.0, 100.0))
}

fn mem_of(v: &[(String, f64)], id: &str) -> Option<f64> {
    v.iter().find(|(n, _)| n.to_lowercase().contains(id)).map(|(_, v)| *v)
}

fn gpu(g: &(String, LUID, bool, String), eng: &[(String, f64)], vram: &[(String, f64)], shared: &[(String, f64)], nvml: Option<&Nvml>) -> GpuMetrics {
    let (id, luid, nvidia, model) = g;
    let mut m = GpuMetrics { id: id.clone(), usage: engine_usage(eng, id), ..Default::default() };
    m.vram_used = mem_of(vram, id).filter(|v| *v > 0.0).or_else(|| mem_of(shared, id)).map(|v| v as u64);
    let mut a = D3DKMT_ADAPTER_PERFDATA::default();
    if unsafe { d3dkmt(*luid, KMTQAITYPE_ADAPTERPERFDATA, &mut a) } {
        let (t, p, f, c) = (a.Temperature, a.Power, a.FanRPM, a.MemoryFrequency);
        m.temp = (t > 0 && t < 1500).then_some(t as f64 / 10.0);
        m.power_pct = (p > 0 && p < 3000).then_some(p as f64 / 10.0);
        m.fan_rpm = (f > 0).then_some(f);
        m.mem_clock_mhz = (c > 0).then_some(c as f64 / 1e6);
    }
    let mut n = D3DKMT_NODE_PERFDATA::default();
    if unsafe { d3dkmt(*luid, KMTQAITYPE_NODEPERFDATA, &mut n) } {
        let f = n.Frequency;
        m.clock_mhz = (f > 0).then_some(f as f64 / 1e6);
    }
    let Some(nv) = nvml.filter(|_| *nvidia) else { return m };
    let count = nv.device_count().unwrap_or(0);
    let Some(d) = (0..count).filter_map(|i| nv.device_by_index(i).ok()).find(|d| count == 1 || d.name().is_ok_and(|n| n.trim() == model)) else { return m };
    m.temp = d.temperature(TemperatureSensor::Gpu).ok().map(f64::from).or(m.temp);
    m.clock_mhz = d.clock_info(Clock::Graphics).ok().map(f64::from).or(m.clock_mhz);
    m.mem_clock_mhz = d.clock_info(Clock::Memory).ok().map(f64::from).or(m.mem_clock_mhz);
    m.power_w = d.power_usage().ok().map(|w| w as f64 / 1000.0);
    if let Ok(r) = d.current_throttle_reasons() {
        let thermal = ThrottleReasons::SW_THERMAL_SLOWDOWN | ThrottleReasons::HW_THERMAL_SLOWDOWN;
        m.thermal_limit = r.intersects(thermal);
        for (f, t) in [
            (thermal, "Límite térmico"),
            (ThrottleReasons::SW_POWER_CAP, "Límite de consumo"),
            (ThrottleReasons::HW_POWER_BRAKE_SLOWDOWN, "Freno de alimentación externa"),
        ] {
            if r.intersects(f) {
                m.limits.push(t.into());
            }
        }
    }
    m
}

// ---------- LibreHardwareMonitor (servidor web local opcional, puerto 8085)

#[derive(Clone, Default, Debug, PartialEq)]
pub struct Lhm {
    pub cpu_temp: Option<f64>,
    pub cpu_power: Option<f64>,
}

fn watch_lhm(out: Weak<Mutex<Option<(Instant, Lhm)>>>) {
    std::thread::spawn(move || {
        let ag: ureq::Agent = ureq::Agent::config_builder().timeout_global(Some(Duration::from_millis(800))).build().into();
        loop {
            let r = ag.get("http://127.0.0.1:8085/data.json").call().ok().and_then(|mut r| r.body_mut().read_to_string().ok());
            let v = r.and_then(|t| serde_json::from_str(&t).ok()).map(|j| parse_lhm(&j)).filter(|l| *l != Lhm::default());
            let wait = if v.is_some() { 2 } else { 30 };
            let Some(o) = out.upgrade() else { return };
            *o.lock().unwrap_or_else(|e| e.into_inner()) = v.map(|v| (Instant::now(), v));
            drop(o);
            std::thread::sleep(Duration::from_secs(wait));
        }
    });
}

fn parse_lhm(j: &serde_json::Value) -> Lhm {
    fn num(v: &serde_json::Value) -> Option<f64> {
        v["Value"].as_str()?.split_whitespace().next()?.replace(',', ".").parse().ok()
    }
    fn walk(n: &serde_json::Value, in_cpu: bool, group: &str, out: &mut Lhm) {
        let text = n["Text"].as_str().unwrap_or("");
        let in_cpu = in_cpu || n["ImageURL"].as_str().is_some_and(|u| u.ends_with("cpu.png"));
        if in_cpu {
            match group {
                "Temperatures" if text == "CPU Package" || text.starts_with("Core (Tctl") => out.cpu_temp = out.cpu_temp.or(num(n)),
                "Powers" if text == "CPU Package" || text == "Package" => out.cpu_power = out.cpu_power.or(num(n)),
                _ => {}
            }
        }
        for c in n["Children"].as_array().into_iter().flatten() {
            walk(c, in_cpu, text, out);
        }
    }
    let mut o = Lhm::default();
    walk(j, false, "", &mut o);
    o
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn lhm() {
        let j = serde_json::json!({"Text":"Sensor","Children":[{"Text":"PC","Children":[
            {"Text":"NVIDIA","ImageURL":"images_icon/nvidia.png","Children":[{"Text":"Powers","Children":[{"Text":"Package","Value":"200,0 W"}]}]},
            {"Text":"Intel Core","ImageURL":"images_icon/cpu.png","Children":[
                {"Text":"Temperatures","Children":[{"Text":"CPU Core #1","Value":"50,0 °C"},{"Text":"CPU Package","Value":"61,5 °C"}]},
                {"Text":"Powers","Children":[{"Text":"CPU Package","Value":"45.2 W"}]}]}]}]});
        assert_eq!(parse_lhm(&j), Lhm { cpu_temp: Some(61.5), cpu_power: Some(45.2) });
    }
    #[test]
    fn uso_por_motor() {
        let id = "0x00000000_0x0000d1f2";
        let e = |pid, l: &str, eng, v| (format!("pid_{pid}_luid_{l}_phys_0_eng_{eng}_engtype_3D"), v);
        let up = "0x00000000_0x0000D1F2";
        let v = [e(1, up, 0, 30.0), e(2, up, 0, 25.0), e(1, up, 1, 40.0), e(1, "0x00000000_0x0000FFFF", 0, 99.0)];
        assert_eq!(engine_usage(&v, id), Some(55.0));
        assert_eq!(engine_usage(&[], id), None);
    }
}
