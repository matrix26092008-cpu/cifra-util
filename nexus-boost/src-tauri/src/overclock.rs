//! Diagnóstico de compatibilidad con overclock. NEXUS BOOST no escribe frecuencias ni voltajes:
//! solo evalúa la plataforma y remite a la herramienta oficial.
use crate::model::Hardware;
use serde::Serialize;

#[derive(Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Assessment {
    /// "yes" | "no" | "unknown"
    pub cpu: &'static str,
    pub cpu_reason: String,
    pub cpu_tool: Option<&'static str>,
    pub memory: &'static str,
    pub memory_reason: String,
    pub gpu_reason: String,
    pub gpu_tool: Option<&'static str>,
}

/// Primer chipset reconocido en el nombre de la placa ("Z790", "B650E"...).
fn chipset(board: &str) -> Option<String> {
    board.to_uppercase().split(|c: char| !c.is_ascii_alphanumeric()).find_map(|w| {
        let b = w.as_bytes();
        (b.len() >= 4 && b"ZXBHAQW".contains(&b[0]) && b[1..4].iter().all(u8::is_ascii_digit)).then(|| w.chars().take(4).collect())
    })
}

fn cpu(model: &str, board: &str, laptop: bool) -> (&'static str, String, Option<&'static str>) {
    let m = model.to_uppercase();
    let chip = chipset(board);
    let letter = chip.as_ref().and_then(|c| c.chars().next());
    let name = chip.clone().unwrap_or_default();
    if m.contains("RYZEN") {
        if laptop {
            return ("no", "Los Ryzen de portátil dependen de los límites térmicos del fabricante del equipo.".into(), None);
        }
        // Zen 5 X3D (9000) está desbloqueado; las series 5000 y 7000 X3D no.
        let x3d = m.split(|c: char| !c.is_ascii_alphanumeric()).find(|w| w.ends_with("X3D"));
        if x3d.is_some_and(|w| w.starts_with(['5', '7'])) {
            return ("no", "Los Ryzen X3D de esta generación tienen el multiplicador bloqueado para proteger la 3D V-Cache.".into(), None);
        }
        return match letter {
            Some('B' | 'X') => ("yes", format!("Procesador desbloqueado y chipset {name} compatible. Precision Boost Overdrive se gestiona con Ryzen Master o la BIOS."), Some("ryzenmaster")),
            Some('A') => ("no", format!("El chipset {name} no permite overclock de CPU."), None),
            _ => ("unknown", "No se ha podido identificar el chipset de la placa base.".into(), Some("ryzenmaster")),
        };
    }
    if m.contains("INTEL") {
        let unlocked = m
            .split(|c: char| !c.is_ascii_alphanumeric())
            .any(|w| w.len() >= 4 && w.chars().filter(char::is_ascii_digit).count() >= 3 && ["K", "KF", "KS", "HX", "HK", "XE"].iter().any(|s| w.ends_with(s)));
        if !unlocked {
            return ("no", "El multiplicador de este procesador Intel está bloqueado de fábrica (solo se desbloquea en las variantes K, KF, KS, HK y HX).".into(), None);
        }
        if laptop {
            return ("unknown", "Procesador desbloqueado, pero el fabricante del portátil decide si lo permite.".into(), Some("xtu"));
        }
        return match letter {
            Some('Z' | 'X') => ("yes", format!("Procesador desbloqueado y chipset {name} compatible. Se gestiona con Intel XTU o la BIOS."), Some("xtu")),
            Some(_) => ("no", format!("El procesador está desbloqueado, pero el chipset {name} no permite cambiar el multiplicador (hace falta serie Z).")
                , None),
            None => ("unknown", "Procesador desbloqueado, pero no se ha podido identificar el chipset.".into(), Some("xtu")),
        };
    }
    ("unknown", "No hay información fiable de overclock para este procesador.".into(), None)
}

pub fn assess(hw: &Hardware) -> Assessment {
    let (c, cpu_reason, cpu_tool) = cpu(&hw.cpu.model, &hw.board, hw.is_laptop);
    let slow = hw.ram.modules.iter().find_map(|m| Some((m.rated_mts?, m.configured_mts?)).filter(|(r, c)| *c + 60 < *r));
    let (memory, memory_reason) = match slow {
        Some((r, c)) => ("yes", format!("La RAM funciona a {c} MT/s y declara {r} MT/s. Activa el perfil XMP/EXPO desde la BIOS.")),
        None if hw.ram.modules.is_empty() => ("unknown", "El firmware no ha facilitado los datos de los módulos.".into()),
        None => ("unknown", "La RAM funciona a la velocidad que declara a Windows. Un perfil XMP/EXPO superior solo se ve desde la BIOS.".into()),
    };
    let main = hw.gpus.iter().find(|g| !g.integrated).or(hw.gpus.first());
    let (gpu_reason, gpu_tool) = match main {
        Some(g) if hw.is_laptop => (format!("{}: en portátiles el margen lo fija el fabricante. Consulta su software oficial.", g.model), tool_for(&g.vendor)),
        Some(g) if g.integrated => (format!("{}: gráfica integrada, comparte límite térmico con la CPU.", g.model), None),
        Some(g) => (format!("{}: el ajuste se hace con la herramienta del fabricante, que respeta los límites del firmware.", g.model), tool_for(&g.vendor)),
        None => ("No se ha detectado ninguna GPU.".into(), None),
    };
    Assessment { cpu: c, cpu_reason, cpu_tool, memory, memory_reason, gpu_reason, gpu_tool }
}

fn tool_for(vendor: &str) -> Option<&'static str> {
    match vendor {
        "NVIDIA" => Some("nvidia"),
        "AMD" => Some("adrenalin"),
        "Intel" => Some("intelgfx"),
        _ => None,
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    fn c(m: &str, b: &str) -> &'static str {
        cpu(m, b, false).0
    }
    #[test]
    fn plataformas() {
        assert_eq!(c("13th Gen Intel(R) Core(TM) i7-13700K", "ASUS PRIME Z790-P"), "yes");
        assert_eq!(c("13th Gen Intel(R) Core(TM) i7-13700K", "MSI PRO B760M-A"), "no");
        assert_eq!(c("12th Gen Intel(R) Core(TM) i5-12400F", "MSI PRO Z690"), "no");
        assert_eq!(c("Intel(R) Core(TM) Ultra 9 285K", "ROG STRIX Z890-E"), "yes");
        assert_eq!(c("AMD Ryzen 5 5600X 6-Core Processor", "Gigabyte B550 AORUS ELITE"), "yes");
        assert_eq!(c("AMD Ryzen 5 5600X 6-Core Processor", "Gigabyte A520M S2H"), "no");
        assert_eq!(c("AMD Ryzen 7 5800X3D 8-Core Processor", "X570 TOMAHAWK"), "no");
        assert_eq!(c("AMD Ryzen 7 9800X3D 8-Core Processor", "X870E AORUS"), "yes");
        assert_eq!(c("AMD Ryzen 9 7950X3D 16-Core Processor", "X670E HERO"), "no");
        assert_eq!(c("AMD Ryzen 5 5600X", "OEM"), "unknown");
        assert_eq!(cpu("AMD Ryzen 7 7840HS", "", true).0, "no");
    }
}
