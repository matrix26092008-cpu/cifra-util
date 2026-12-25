//! Diagnóstico: problemas de rendimiento detectados que el usuario debe conocer.
use crate::model::*;
use serde::Serialize;

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Finding {
    /// "critical" | "warning" | "info"
    pub level: &'static str,
    pub module: &'static str,
    pub title: String,
    pub detail: String,
}

pub struct Input<'a> {
    pub hw: &'a Hardware,
    pub net: &'a Network,
    pub displays: &'a Displays,
    pub metrics: &'a Metrics,
    pub procs: &'a [Process],
    pub cpu_limit: f64,
    pub gpu_limit: f64,
    pub this_year: i32,
}

/// Año de una fecha de controlador ("MM-DD-AAAA").
fn year(d: &str) -> Option<i32> {
    d.split(['-', '/']).find(|p| p.len() == 4)?.parse().ok()
}

pub fn detect(i: &Input) -> Vec<Finding> {
    let mut f = vec![];
    let mut add = |level, module, title: String, detail: String| f.push(Finding { level, module, title, detail });
    let m = i.metrics;

    if m.on_battery {
        add("warning", "cpu", "Funcionando con batería".into(), "Windows y el firmware limitan CPU y GPU. Conecta el cargador para jugar.".into());
    }
    if let Some(t) = m.cpu.temp.filter(|t| *t >= i.cpu_limit) {
        add("critical", "cpu", format!("CPU a {t:.0} °C"), "Supera tu límite configurado. Revisa ventilación, polvo y pasta térmica antes de optimizar.".into());
    }
    if m.cpu.throttling == Some(true) {
        add("critical", "cpu", "Rendimiento de CPU limitado".into(), format!("El firmware limita la CPU al {:.0} % de su rendimiento (temperatura, consumo o alimentación).", m.cpu.limit_pct.unwrap_or(0.0)));
    }
    for g in &m.gpus {
        let name = i.hw.gpus.iter().find(|h| h.id == g.id).map_or("GPU", |h| h.model.as_str());
        if let Some(t) = g.temp.filter(|t| *t >= i.gpu_limit) {
            add("critical", "gpu", format!("{name} a {t:.0} °C"), "Supera tu límite configurado. Revisa los ventiladores y el flujo de aire de la caja.".into());
        }
        if g.thermal_limit {
            add("critical", "gpu", format!("{name}: límite térmico activo"), "El controlador está bajando la frecuencia por temperatura.".into());
        }
    }

    let ram = &i.hw.ram;
    if let Some((r, c)) = ram.modules.iter().find_map(|m| Some((m.rated_mts?, m.configured_mts?)).filter(|(r, c)| c + 60 < *r)) {
        add("warning", "ram", format!("RAM a {c} MT/s de {r} MT/s"), "Los módulos admiten más velocidad. Activa el perfil XMP/EXPO en la BIOS.".into());
    }
    if ram.modules.len() == 1 && !i.hw.is_laptop && !ram.modules[0].kind.as_deref().unwrap_or("").starts_with("LP") {
        add("warning", "ram", "Un solo módulo de RAM".into(), "La memoria trabaja en un canal. Un segundo módulo igual activa el doble canal, con efecto notable en juegos limitados por CPU o con gráfica integrada.".into());
    }
    if m.ram_total > 0 {
        let pct = m.ram_used as f64 * 100.0 / m.ram_total as f64;
        if pct >= 85.0 {
            add("warning", "ram", format!("RAM al {pct:.0} %"), "Windows puede empezar a paginar a disco y provocar tirones. Cierra las aplicaciones con más consumo desde RAM Boost.".into());
        }
    }

    for d in &i.displays.items {
        if d.current.hz + 1 < d.max_hz_current_res {
            add("warning", "display", format!("{} a {} Hz de {} Hz", d.name, d.current.hz, d.max_hz_current_res), "El monitor admite más frecuencia a esta resolución. Cámbiala en Display Boost.".into());
        } else if d.max_hz_current_res + 1 < d.max_hz {
            add("info", "display", format!("{}: hasta {} Hz a menor resolución", d.name, d.max_hz), format!("A la resolución actual el máximo es {} Hz por límite del panel, el cable ({}) o la GPU.", d.max_hz_current_res, d.connection));
        }
        let on_igpu = i.hw.gpus.iter().any(|g| g.id == d.gpu_id && g.integrated);
        if on_igpu && !i.hw.is_laptop && i.hw.gpus.iter().any(|g| !g.integrated) {
            add("critical", "display", format!("{} está conectado a la gráfica integrada", d.name), "Tienes una GPU dedicada. Conecta el cable del monitor a la tarjeta gráfica, no a la placa base.".into());
        }
    }

    if let Some(w) = &i.net.wifi {
        if w.signal_pct < 60 {
            add("warning", "wifi", format!("Señal WiFi débil ({} %)", w.signal_pct), "Acerca el equipo al router o usa un punto de acceso. La señal débil causa reintentos y picos de ping.".into());
        }
        if w.band.as_deref() == Some("2,4 GHz") {
            add("warning", "wifi", "Conectado a 2,4 GHz".into(), "Banda lenta y saturada. Usa la red de 5 o 6 GHz si tu router la ofrece.".into());
        }
        if let Some(n) = w.overlapping.filter(|n| *n >= 4) {
            add("info", "wifi", format!("{n} redes solapan tu canal"), "Cambia el canal del router a uno menos ocupado.".into());
        }
        let extra = if i.net.ethernet_available { "Tu equipo tiene un puerto Ethernet libre." } else { "Un cable elimina las interferencias." };
        let unstable = m.net.jitter.is_some_and(|j| j > 8.0) || m.net.loss.is_some_and(|l| l > 1.0);
        if unstable || i.net.ethernet_available {
            add(if unstable { "warning" } else { "info" }, "wifi", "Ethernet recomendado".into(), format!("{extra} Es la mejora más fiable de estabilidad para jugar en línea."));
        }
    }
    if !i.net.connected {
        add("warning", "wifi", "Sin conexión a Internet".into(), "No hay ningún adaptador con salida a Internet.".into());
    }

    let old = |d: &Option<String>| d.as_deref().and_then(year).filter(|y| i.this_year - y >= 2);
    if let Some(y) = old(&i.net.driver_date) {
        add("info", "wifi", format!("Controlador de red de {y}"), format!("{}: comprueba si el fabricante tiene una versión más reciente.", i.net.adapter));
    }
    for g in &i.hw.gpus {
        // La fecha 2006 es la de los controladores genéricos de Microsoft.
        if let Some(y) = old(&g.driver_date).filter(|y| *y > 2006) {
            add("warning", "gpu", format!("Controlador gráfico de {y}"), format!("{}: los controladores nuevos incluyen optimizaciones por juego.", g.model));
        }
        if g.vendor == "Microsoft" {
            add("critical", "gpu", "Sin controlador del fabricante".into(), "Windows usa un controlador gráfico genérico. Instala el oficial de tu GPU.".into());
        }
    }

    for p in i.procs.iter().filter(|p| p.cpu >= 10.0 && p.protected.is_none()).take(3) {
        add("warning", "cpu", format!("{} usa el {:.0} % de la CPU", p.name, p.cpu), "Ciérrala antes de jugar si no la necesitas.".into());
    }
    f.sort_by_key(|x| ["critical", "warning", "info"].iter().position(|l| *l == x.level));
    f
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn detecta_problemas_reales_y_ordena() {
        let hw = Hardware {
            gpus: vec![Gpu { id: "i".into(), integrated: true, ..Default::default() }, Gpu { id: "d".into(), driver_date: Some("3-14-2022".into()), ..Default::default() }],
            ram: Ram { modules: vec![RamModule { rated_mts: Some(6000), configured_mts: Some(4800), ..Default::default() }], ..Default::default() },
            ..Default::default()
        };
        let net = Network { connected: true, wifi: Some(Wifi { signal_pct: 40, band: Some("2,4 GHz".into()), ..Default::default() }), ..Default::default() };
        let d = Displays { items: vec![Display { name: "M".into(), gpu_id: "i".into(), current: Mode { w: 1, h: 1, hz: 60 }, max_hz: 144, max_hz_current_res: 144, ..Default::default() }], ..Default::default() };
        let m = Metrics { cpu: CpuMetrics { temp: Some(97.0), ..Default::default() }, ..Default::default() };
        let r = detect(&Input { hw: &hw, net: &net, displays: &d, metrics: &m, procs: &[], cpu_limit: 90.0, gpu_limit: 85.0, this_year: 2026 });
        let has = |s: &str| r.iter().any(|f| f.title.contains(s));
        assert!(has("97 °C") && has("4800 MT/s de 6000") && has("Un solo módulo") && has("60 Hz de 144") && has("gráfica integrada"));
        assert!(has("Señal WiFi débil") && has("2,4 GHz") && has("Controlador gráfico de 2022"));
        assert_eq!(r[0].level, "critical");
    }
    #[test]
    fn equipo_sano_sin_avisos() {
        let r = detect(&Input {
            hw: &Hardware::default(),
            net: &Network { connected: true, ..Default::default() },
            displays: &Displays::default(),
            metrics: &Metrics::default(),
            procs: &[],
            cpu_limit: 90.0,
            gpu_limit: 85.0,
            this_year: 2026,
        });
        assert!(r.is_empty(), "{r:?}");
    }
}
