//! Catálogo de optimizaciones. Es una función pura: hechos del equipo -> optimizaciones
//! con su compatibilidad, su motivo y los cambios exactos que harían.
use crate::change::*;
use crate::model::*;
use serde::Serialize;

pub const PLAN_BALANCED: &str = "381b4222-f694-41f0-9685-ff5bb260df2e";
pub const PLAN_HIGH: &str = "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c";
pub const PLAN_ULTIMATE: &str = "e9a42b02-d5df-448d-aa00-03f14749eb61";
pub const MODE_BEST: &str = "ded574b5-45a0-4f42-8737-46345c09c238";

#[derive(Clone, Debug, Default)]
pub struct Facts {
    pub hw: Hardware,
    pub power: PowerFacts,
    pub net: Network,
    pub on_battery: bool,
    pub hot: bool,
    pub windows_vrr: Option<bool>,
    pub vrr_capable: bool,
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Optimization {
    pub id: &'static str,
    pub module: &'static str,
    pub title: &'static str,
    pub description: &'static str,
    /// Qué se puede esperar de verdad, sin cifras inventadas.
    pub expect: &'static str,
    pub risk: &'static str,
    pub needs_admin: bool,
    pub restart: Option<&'static str>,
    pub recommended: bool,
    pub reason: String,
    pub incompatible: Option<String>,
    /// "recommended" | "available" | "applied" | "incompatible"; lo calcula `annotate`.
    pub status: &'static str,
    /// Aplicada por NEXUS BOOST (reversible) frente a "ya estaba así".
    pub by_us: bool,
    #[serde(skip)]
    pub changes: Vec<Change>,
}

fn has_setting(f: &Facts, sub: &str, set: &str) -> bool {
    f.power.settings.iter().any(|(a, b)| a == sub && b == set)
}

/// Ryzen con 3D V-Cache en uno solo de sus dos CCD: dependen del plan Equilibrado para aparcar núcleos.
pub fn is_dual_ccd_x3d(model: &str) -> bool {
    ["7900X3D", "7950X3D", "9900X3D", "9950X3D", "7945HX3D", "9955HX3D"].iter().any(|m| model.to_uppercase().contains(m))
}

pub fn build(f: &Facts) -> Vec<Optimization> {
    let mut v = vec![];
    let unsupported = (!f.hw.can_optimize).then(|| "Las optimizaciones solo están implementadas en Windows.".to_string());
    let win11 = f.hw.os_build >= 22000;
    let mut add = |o: Optimization| {
        let mut o = o;
        if let Some(u) = &unsupported {
            o.incompatible = Some(u.clone());
        }
        o.needs_admin = o.changes.iter().any(|c| needs_admin(&c.target));
        o.recommended &= o.incompatible.is_none();
        v.push(o);
    };
    let base = Optimization {
        id: "",
        module: "",
        title: "",
        description: "",
        expect: "",
        risk: "Bajo",
        needs_admin: false,
        restart: None,
        recommended: false,
        reason: String::new(),
        incompatible: None,
        status: "available",
        by_us: false,
        changes: vec![],
    };

    // ---- CPU / energía
    add(Optimization {
        id: "power.mode",
        module: "cpu",
        title: "Modo de energía: máximo rendimiento",
        description: "Ajusta el control «Modo de energía» de Windows 11 al enchufar el equipo.",
        expect: "Respuesta más rápida de la frecuencia de CPU. Más consumo y calor.",
        recommended: !f.on_battery && !f.hot,
        reason: power_reason(f, "El modo actual puede retrasar la subida de frecuencia."),
        incompatible: (!f.power.mode_supported).then(|| "Tu versión de Windows no expone la API documentada del modo de energía (Windows 11 22H2 o posterior).".into()),
        changes: vec![Change::new(Target::PowerMode, Val::Str(MODE_BEST.into()))],
        ..base.clone()
    });
    let high = f.power.schemes.iter().any(|(g, _)| g == PLAN_HIGH);
    let x3d = is_dual_ccd_x3d(&f.hw.cpu.model);
    add(Optimization {
        id: "power.plan",
        module: "cpu",
        title: "Plan de energía de alto rendimiento",
        description: "Activa el plan «Alto rendimiento» que ya incluye Windows.",
        expect: "Puede reducir tirones en CPU que cambian mucho de frecuencia; en equipos modernos la diferencia suele ser pequeña.",
        risk: "Medio",
        // Con el modo de energía disponible, el plan es una alternativa opcional, no una suma.
        recommended: !f.on_battery && !f.hot && !x3d && !f.hw.is_laptop && !f.power.mode_supported,
        reason: if f.hw.is_laptop {
            "En portátiles aumenta el calor y puede acabar en throttling: actívalo solo si vigilas las temperaturas.".into()
        } else {
            power_reason(f, "Opcional: mantiene la CPU en frecuencias altas de forma continua.")
        },
        incompatible: if x3d {
            Some("Este Ryzen X3D de dos CCD necesita el plan Equilibrado para dirigir los juegos al CCD con 3D V-Cache.".into())
        } else if !high && f.power.active.as_deref() != Some(PLAN_ULTIMATE) {
            Some("El plan «Alto rendimiento» no existe en este equipo (habitual con Modern Standby).".into())
        } else {
            None
        },
        changes: vec![Change::new(Target::PowerScheme, Val::Str(PLAN_HIGH.into())).ok_if(Val::Str(PLAN_ULTIMATE.into()))],
        ..base.clone()
    });
    let scheme = f.power.active.clone().unwrap_or_default();
    let mut setting = |id, module, title, description, expect, sub: &str, set: &str, recommended, reason: &str, extra: Option<String>| {
        add(Optimization {
            id,
            module,
            title,
            description,
            expect,
            recommended,
            reason: reason.into(),
            incompatible: extra
                .or_else(|| (!has_setting(f, sub, set)).then(|| "El plan de energía de este equipo no ofrece este ajuste.".into())),
            changes: vec![Change::new(
                Target::PowerSetting { scheme: scheme.clone(), sub: sub.into(), setting: set.into() },
                Val::U32(0),
            )],
            ..base.clone()
        })
    };
    setting(
        "power.usb",
        "cpu",
        "Desactivar la suspensión selectiva de USB",
        "Evita que Windows suspenda ratones, teclados o adaptadores USB inactivos (con corriente).",
        "Evita microcortes de periféricos USB. No cambia los FPS.",
        SUB_USB,
        SET_USB,
        false,
        "Útil solo si notas desconexiones o retardo en periféricos USB.",
        None,
    );
    setting(
        "power.pcie",
        "gpu",
        "Desactivar el ahorro de energía PCI Express",
        "Desactiva ASPM (Link State Power Management) con el equipo enchufado.",
        "Elimina la latencia de reactivación del enlace PCIe. Efecto normalmente pequeño.",
        SUB_PCIE,
        SET_ASPM,
        !f.hw.is_laptop && !f.on_battery && f.hw.gpus.iter().any(|g| !g.integrated),
        if f.hw.is_laptop { "En portátiles aumenta el consumo en reposo." } else { "Equipo de sobremesa con GPU dedicada." },
        None,
    );
    let wifi = f.net.kind == "wifi";
    setting(
        "power.wifi",
        "wifi",
        "WiFi sin ahorro de energía",
        "Pone el adaptador inalámbrico en «Rendimiento máximo» con el equipo enchufado.",
        "Suele reducir picos de latencia (jitter) causados por el ahorro de energía. No aumenta los megas contratados.",
        SUB_WIFI,
        SET_WIFI,
        wifi,
        "Estás jugando por WiFi: el ahorro de energía del adaptador es una causa habitual de picos de ping.",
        (!wifi).then(|| "La conexión activa no es WiFi.".into()),
    );

    // ---- Windows / GPU
    add(Optimization {
        id: "win.gamemode",
        module: "gpu",
        title: "Modo Juego de Windows",
        description: "Activa la función oficial que prioriza el juego y aplaza tareas de Windows Update.",
        expect: "FPS más estables cuando hay carga en segundo plano.",
        recommended: true,
        reason: "Está desactivado en tu equipo.".into(),
        changes: vec![Change::new(reg(Hive::Hkcu, GAMEBAR, "AutoGameModeEnabled"), Val::U32(1)).ok_if(Val::Absent)],
        ..base.clone()
    });
    add(Optimization {
        id: "win.dvr",
        module: "gpu",
        title: "Desactivar la grabación en segundo plano",
        description: "Apaga «Grabar lo que ha ocurrido» de Xbox Game Bar. La grabación manual sigue funcionando.",
        expect: "Libera el codificador de vídeo y algo de GPU mientras juegas.",
        recommended: true,
        reason: "La grabación continua está activa y consume recursos en cada partida.".into(),
        changes: vec![Change::new(reg(Hive::Hkcu, GAMEDVR, "HistoricalCaptureEnabled"), Val::U32(0)).ok_if(Val::Absent)],
        ..base.clone()
    });
    add(Optimization {
        id: "win.windowed",
        module: "gpu",
        title: "Optimizaciones para juegos en ventana",
        description: "Ajuste oficial de Windows 11 que usa el modelo de presentación «flip» en juegos DX10/DX11 sin bordes.",
        expect: "Menor latencia en ventana o ventana sin bordes. Sin efecto en DX12 o Vulkan.",
        recommended: true,
        reason: "Reduce la latencia en juegos DX10/DX11 que no van a pantalla completa.".into(),
        incompatible: (!win11).then(|| "Requiere Windows 11.".into()),
        changes: vec![Change::new(Target::DxUser { key: "SwapEffectUpgradeEnable".into() }, Val::Str("1".into()))],
        ..base.clone()
    });
    let hags = f.hw.gpus.iter().any(|g| g.hags_supported == Some(true));
    add(Optimization {
        id: "win.hags",
        module: "gpu",
        title: "Programación de GPU acelerada por hardware",
        description: "Activa HAGS, el ajuste oficial de Configuración > Pantalla > Gráficos.",
        expect: "Resultado variable según juego y controlador; es requisito de DLSS Frame Generation. Mide antes y después.",
        risk: "Medio",
        restart: Some("Reiniciar Windows"),
        reason: "Opcional: puede mejorar o empeorar según el juego, por eso no se marca como recomendada.".into(),
        incompatible: (!hags).then(|| "La GPU o su controlador no declaran soporte de HAGS (WDDM 2.7).".into()),
        changes: vec![Change::new(reg(Hive::Hklm, GFX_DRIVERS, "HwSchMode"), Val::U32(2))],
        ..base.clone()
    });

    // ---- Pantalla
    add(Optimization {
        id: "display.vrr",
        module: "display",
        title: "Frecuencia de actualización variable de Windows",
        description: "Activa VRR del sistema para juegos DX11 a pantalla completa que no lo admiten de forma nativa.",
        expect: "Menos tearing y tirones si el monitor y el controlador admiten VRR. No aumenta los Hz del panel.",
        recommended: f.vrr_capable,
        reason: "El monitor declara un rango de refresco variable.".into(),
        incompatible: (!f.vrr_capable).then(|| "Ningún monitor conectado declara refresco variable en su EDID.".into()),
        changes: vec![Change::new(Target::DxUser { key: "VRROptimizeEnable".into() }, Val::Str("1".into()))],
        ..base.clone()
    });

    // ---- Red cableada
    let eee_changes = f.net.class_key.as_ref().filter(|_| f.net.eee.is_some()).map(|k| {
        vec![Change::new(reg(Hive::Hklm, &format!(r"{NET_CLASS}\{k}"), "*EEE"), Val::Str("0".into()))]
    });
    add(Optimization {
        id: "net.eee",
        module: "wifi",
        title: "Desactivar Energy Efficient Ethernet",
        description: "Cambia el parámetro NDIS estándar *EEE del adaptador de red cableado.",
        expect: "Evita la latencia de reactivación del enlace. Útil sobre todo si hay microcortes; no aumenta la velocidad.",
        risk: "Medio",
        restart: Some("Reiniciar Windows"),
        reason: "Opcional: pruébalo si detectas jitter o microcortes por cable.".into(),
        incompatible: if f.net.kind != "ethernet" {
            Some("La conexión activa no es Ethernet.".into())
        } else if eee_changes.is_none() {
            Some("El controlador del adaptador no ofrece este parámetro.".into())
        } else {
            None
        },
        changes: eee_changes.unwrap_or_default(),
        ..base
    });
    v
}

fn power_reason(f: &Facts, normal: &str) -> String {
    if f.hot {
        "Temperatura por encima de tu límite: primero revisa la refrigeración.".into()
    } else if f.on_battery {
        "Estás usando la batería: conéctalo a la corriente antes de aplicarlo.".into()
    } else {
        normal.into()
    }
}

/// Calcula el estado real leyendo los valores vigentes.
pub fn annotate(opts: &mut [Optimization], ours: &[String], read: impl Fn(&Target) -> R<Val>) {
    for o in opts {
        o.by_us = ours.iter().any(|i| i == o.id);
        let mut err = None;
        let done = !o.changes.is_empty()
            && o.changes.iter().all(|c| match read(&c.target) {
                Ok(v) => c.satisfied_by(&v),
                Err(e) => {
                    err = Some(e);
                    false
                }
            });
        if o.incompatible.is_none() {
            o.incompatible = err;
        }
        o.status = if done && (o.by_us || o.incompatible.is_none()) {
            "applied"
        } else if o.incompatible.is_some() {
            "incompatible"
        } else if o.recommended {
            "recommended"
        } else {
            "available"
        };
    }
}

pub const PROFILES: [&str; 3] = ["balanced", "gaming", "max"];

/// Optimizaciones de sesión por perfil. Ninguna pide administrador ni reinicio:
/// así se pueden aplicar y deshacer solas al abrir y cerrar un juego.
pub fn profile_ids(profile: &str) -> &'static [&'static str] {
    match profile {
        "gaming" => &["win.gamemode", "win.dvr", "power.mode", "power.wifi"],
        "max" => &["win.gamemode", "win.dvr", "power.mode", "power.wifi", "power.pcie", "power.usb", "power.plan"],
        _ => &["win.gamemode"],
    }
}

/// ¿Limita el perfil las aplicaciones en segundo plano con EcoQoS?
pub fn profile_eco(profile: &str) -> bool {
    profile != "balanced"
}

#[cfg(test)]
mod tests {
    use super::*;
    fn facts() -> Facts {
        let mut f = Facts::default();
        f.hw.can_optimize = true;
        f.hw.os_build = 22631;
        f.hw.gpus = vec![Gpu { hags_supported: Some(true), ..Default::default() }];
        f.power = PowerFacts {
            active: Some(PLAN_BALANCED.into()),
            schemes: vec![(PLAN_BALANCED.into(), "".into()), (PLAN_HIGH.into(), "".into())],
            mode_supported: true,
            settings: POWER_SETTINGS.iter().map(|(a, b, _)| (a.to_string(), b.to_string())).collect(),
        };
        f.net = Network { kind: "ethernet".into(), class_key: Some("0007".into()), eee: Some("1".into()), ..Default::default() };
        f.vrr_capable = true;
        f
    }
    fn get<'a>(v: &'a [Optimization], id: &str) -> &'a Optimization {
        v.iter().find(|o| o.id == id).unwrap()
    }

    #[test]
    fn todo_cambio_del_catalogo_pasa_la_lista_blanca() {
        for o in build(&facts()).iter().filter(|o| o.incompatible.is_none()) {
            assert!(!o.changes.is_empty(), "{}", o.id);
            for c in &o.changes {
                validate(&c.target, &c.value).unwrap_or_else(|e| panic!("{}: {e}", o.id));
            }
        }
    }
    #[test]
    fn perfiles_sin_admin_ni_reinicio_y_con_ids_reales() {
        let v = build(&facts());
        for id in PROFILES.iter().flat_map(|p| profile_ids(p)) {
            let o = get(&v, id);
            assert!(!o.needs_admin && o.restart.is_none(), "{id}");
        }
    }
    #[test]
    fn compatibilidad_segun_hardware() {
        let mut f = facts();
        assert!(get(&build(&f), "power.wifi").incompatible.is_some());
        f.net.kind = "wifi".into();
        assert!(get(&build(&f), "power.wifi").recommended);
        assert!(get(&build(&f), "net.eee").incompatible.is_some());
        f.hw.cpu.model = "AMD Ryzen 9 7950X3D 16-Core Processor".into();
        assert!(get(&build(&f), "power.plan").incompatible.is_some());
        assert!(!is_dual_ccd_x3d("AMD Ryzen 7 7800X3D"));
        f.hot = true;
        assert!(!get(&build(&f), "power.mode").recommended);
        f.hw.can_optimize = false;
        assert!(build(&f).iter().all(|o| o.incompatible.is_some() && !o.recommended));
    }
    #[test]
    fn estados() {
        let f = facts();
        let mut v = build(&f);
        annotate(&mut v, &["win.hags".into()], |t| {
            Ok(match t {
                Target::Reg { name, .. } if name == "HwSchMode" => Val::U32(2),
                Target::PowerSetting { .. } => Val::U32(1),
                _ => Val::Absent,
            })
        });
        assert_eq!((get(&v, "win.hags").status, get(&v, "win.hags").by_us), ("applied", true));
        assert_eq!((get(&v, "win.gamemode").status, get(&v, "win.gamemode").by_us), ("applied", false));
        assert_eq!(get(&v, "power.mode").status, "recommended");
        assert_eq!(get(&v, "power.usb").status, "available");
        assert_eq!(get(&v, "power.wifi").status, "incompatible");
    }
}
