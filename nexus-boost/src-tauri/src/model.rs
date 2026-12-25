//! Tipos compartidos entre el backend y la interfaz (serializados en camelCase).
use serde::{Deserialize, Serialize};

pub type R<T> = Result<T, String>;

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Hardware {
    pub os: String,
    pub os_build: u32,
    pub cpu: Cpu,
    pub gpus: Vec<Gpu>,
    pub ram: Ram,
    pub board: String,
    pub is_laptop: bool,
    pub elevated: bool,
    /// Falso en plataformas donde solo hay lectura (Linux/macOS por ahora).
    pub can_optimize: bool,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Cpu {
    pub vendor: String,
    pub model: String,
    pub cores: u32,
    pub threads: u32,
    pub base_mhz: Option<u32>,
    /// Frecuencia máxima anunciada por CPUID 0x16. AMD no la expone: queda en None.
    pub max_mhz: Option<u32>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Gpu {
    /// LUID del adaptador ("0x00000000_0x0000d1f2"): enlaza DXGI, PDH y D3DKMT.
    pub id: String,
    pub vendor: String,
    pub model: String,
    pub integrated: bool,
    pub vram_bytes: u64,
    pub shared_bytes: u64,
    pub driver_version: Option<String>,
    pub driver_date: Option<String>,
    pub hags_supported: Option<bool>,
    pub hags_enabled: Option<bool>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Ram {
    pub total_bytes: u64,
    pub modules: Vec<RamModule>,
    pub slots: u32,
}

#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct RamModule {
    pub slot: String,
    pub size_mb: u64,
    pub kind: Option<String>,
    pub rated_mts: Option<u32>,
    pub configured_mts: Option<u32>,
    pub manufacturer: Option<String>,
    pub part: Option<String>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Metrics {
    pub ts: i64,
    pub cpu: CpuMetrics,
    pub gpus: Vec<GpuMetrics>,
    pub ram_used: u64,
    pub ram_total: u64,
    pub on_battery: bool,
    pub net: NetMetrics,
    pub fps: Option<Fps>,
    pub hz: Option<f64>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct CpuMetrics {
    pub usage: Option<f64>,
    pub mhz: Option<f64>,
    pub temp: Option<f64>,
    pub temp_source: Option<String>,
    pub power_w: Option<f64>,
    /// % de rendimiento máximo permitido por firmware/térmica (100 = sin límite).
    pub limit_pct: Option<f64>,
    pub throttling: Option<bool>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct GpuMetrics {
    pub id: String,
    pub usage: Option<f64>,
    pub temp: Option<f64>,
    pub clock_mhz: Option<f64>,
    pub mem_clock_mhz: Option<f64>,
    pub vram_used: Option<u64>,
    pub power_w: Option<f64>,
    pub power_pct: Option<f64>,
    pub fan_rpm: Option<u32>,
    pub limits: Vec<String>,
    pub thermal_limit: bool,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct NetMetrics {
    pub target: String,
    pub method: String,
    pub ping: Option<f64>,
    pub jitter: Option<f64>,
    pub loss: Option<f64>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Fps {
    pub pid: u32,
    pub process: String,
    pub fps: f64,
    pub low1: Option<f64>,
    pub frame_ms: f64,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Network {
    pub connected: bool,
    pub iface_guid: String,
    pub name: String,
    pub adapter: String,
    pub manufacturer: Option<String>,
    /// "wifi" | "ethernet" | "other"
    pub kind: String,
    pub link_mbps: Option<f64>,
    pub ipv4: Option<String>,
    pub gateway: Option<String>,
    pub dns: Vec<String>,
    pub has_ipv6_dns: bool,
    pub dns_is_manual: bool,
    pub driver_version: Option<String>,
    pub driver_date: Option<String>,
    pub wifi: Option<Wifi>,
    /// Clave de registro de clase del adaptador (NNNN), para parámetros NDIS documentados.
    pub class_key: Option<String>,
    pub eee: Option<String>,
    pub ethernet_available: bool,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Wifi {
    pub ssid: Option<String>,
    pub signal_pct: u32,
    pub rssi: Option<i32>,
    pub band: Option<String>,
    pub channel: Option<u32>,
    pub standard: Option<String>,
    /// Otras redes visibles en canales que solapan con el actual.
    pub overlapping: Option<u32>,
    pub note: Option<String>,
}

#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, Hash, PartialOrd, Ord, Serialize, Deserialize)]
pub struct Mode {
    pub w: u32,
    pub h: u32,
    pub hz: u32,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Display {
    pub device: String,
    pub name: String,
    pub primary: bool,
    pub gpu_id: String,
    pub gpu: String,
    pub connection: String,
    pub current: Mode,
    pub exact_hz: Option<f64>,
    pub modes: Vec<Mode>,
    pub max_hz: u32,
    pub max_hz_current_res: u32,
    pub edid: Option<crate::edid::EdidInfo>,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Displays {
    pub items: Vec<Display>,
    pub windows_vrr: Option<bool>,
    pub tearing_support: Option<bool>,
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Process {
    pub pid: u32,
    pub parent: u32,
    pub name: String,
    pub path: Option<String>,
    pub mem: u64,
    pub cpu: f64,
    pub has_window: bool,
    /// Motivo por el que no se permite cerrar; None = se puede cerrar.
    pub protected: Option<String>,
    #[serde(skip)]
    pub critical: bool,
    #[serde(skip)]
    pub session0: bool,
    #[serde(skip)]
    pub started: u64,
    #[serde(skip)]
    pub cpu_time: u64,
}

#[derive(Clone, Debug, Default, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct StartupItem {
    pub id: String,
    pub name: String,
    pub command: String,
    pub scope: String,
    pub enabled: bool,
    pub needs_admin: bool,
}

#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Game {
    pub id: String,
    pub name: String,
    pub source: String,
    /// Carpeta de instalación, o ruta del .exe en los juegos añadidos a mano.
    pub path: String,
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Tool {
    pub id: String,
    pub name: String,
    pub purpose: String,
    pub installed: bool,
    pub version: Option<String>,
}

/// Datos de energía que necesita el catálogo.
#[derive(Clone, Debug, Default)]
pub struct PowerFacts {
    pub active: Option<String>,
    pub schemes: Vec<(String, String)>,
    pub mode_supported: bool,
    /// Ajustes (subgrupo, ajuste) que existen de verdad en el plan activo.
    pub settings: Vec<(String, String)>,
}

pub fn now() -> i64 {
    std::time::SystemTime::now().duration_since(std::time::UNIX_EPOCH).map(|d| d.as_secs() as i64).unwrap_or(0)
}
