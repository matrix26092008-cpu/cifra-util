//! Frontera con el sistema operativo. Añadir Linux o macOS = implementar este trait.
use crate::engine::Backend;
use crate::model::*;
use std::net::Ipv4Addr;
use std::time::Duration;

#[cfg(windows)]
pub mod windows;
#[cfg(windows)]
pub use self::windows::Windows as Native;
#[cfg(not(windows))]
pub mod generic;
#[cfg(not(windows))]
pub use self::generic::Generic as Native;

/// Lector de métricas con estado (contadores abiertos entre muestras).
pub trait Sampler: Send {
    /// Rellena CPU, GPU, RAM y batería.
    fn sample(&mut self) -> Metrics;
}

/// Contador de fotogramas del sistema.
pub trait FpsMeter: Send {
    fn read(&self, pid: u32) -> Option<Fps>;
}

/// Estado EcoQoS previo de un proceso, para restaurarlo.
#[derive(Clone, Debug, serde::Serialize, serde::Deserialize)]
pub struct EcoState {
    pub pid: u32,
    pub started: u64,
    pub control: u32,
    pub state: u32,
}

const NO: &str = "Función no implementada en este sistema operativo";

pub trait Platform: Backend {
    fn hardware(&self) -> Hardware;
    fn sampler(&self) -> Box<dyn Sampler>;
    fn network(&self) -> Network;
    fn icmp(&self, _ip: Ipv4Addr, _timeout: Duration) -> Option<f64> {
        None
    }
    /// Procesos con `protected` ya calculado. `cpu` queda a 0: la calcula quien compara dos lecturas.
    fn processes(&self) -> Vec<Process>;
    fn power(&self) -> PowerFacts {
        PowerFacts::default()
    }
    fn displays(&self) -> Displays {
        Displays::default()
    }
    /// Cambia el modo sin guardarlo; `None` vuelve al modo guardado.
    fn preview_mode(&self, _device: &str, _mode: Option<Mode>) -> R<()> {
        Err(NO.into())
    }
    fn startup(&self) -> Vec<StartupItem> {
        vec![]
    }
    fn games(&self) -> Vec<Game> {
        vec![]
    }
    fn tools(&self) -> Vec<Tool> {
        vec![]
    }
    fn close(&self, _pid: u32, _started: u64, _force: bool) -> R<()> {
        Err(NO.into())
    }
    fn eco_on(&self, _p: &Process) -> Option<EcoState> {
        None
    }
    fn eco_restore(&self, _s: &EcoState) {}
    fn fps(&self) -> R<Box<dyn FpsMeter>> {
        Err(NO.into())
    }
    fn restart_as_admin(&self) -> R<()> {
        Err(NO.into())
    }
    fn open_url(&self, _url: &str) -> R<()> {
        Err(NO.into())
    }
}
