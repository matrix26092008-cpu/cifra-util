//! Prueba contra un Windows REAL: lee el hardware y aplica y restaura cambios de verdad.
//! Modifica el sistema, así que solo se ejecuta con NEXUS_SYSTEM_TESTS=1 (máquina desechable).
#![cfg(windows)]
use nexus_boost_lib::change::*;
use nexus_boost_lib::core::Core;
use nexus_boost_lib::engine::{self, Backend, Request};
use nexus_boost_lib::platform::Platform;
use serde_json::{json, Value};
use std::sync::Arc;

fn enabled() -> bool {
    std::env::var("NEXUS_SYSTEM_TESTS").is_ok_and(|v| v == "1")
}

fn start() -> Arc<Core> {
    let c = Core::new(None, Box::new(|_, _| {})).unwrap();
    c.spawn();
    c
}

fn call(c: &Arc<Core>, m: &str, a: Value) -> Value {
    c.dispatch(m, a).unwrap_or_else(|e| panic!("{m}: {e}"))
}

#[test]
fn lee_datos_reales() {
    if !enabled() {
        return;
    }
    let c = start();
    let i = call(&c, "init", json!({}));
    println!("HARDWARE {}", serde_json::to_string_pretty(&i["hardware"]).unwrap());
    assert!(!i["hardware"]["cpu"]["model"].as_str().unwrap().is_empty());
    assert!(i["hardware"]["cpu"]["cores"].as_u64().unwrap() > 0);
    assert!(i["hardware"]["osBuild"].as_u64().unwrap() >= 10000);
    let n = call(&c, "network", json!({}));
    println!("RED conectada={} tipo={} adaptador={} enlace={}", n["connected"], n["kind"], n["adapter"], n["linkMbps"]);
    assert_eq!(n["connected"], true);
    println!("PANTALLAS {}", call(&c, "displays", json!({}))["items"].as_array().unwrap().iter().map(|d| format!("{} {} máx {} modos {}", d["name"], d["current"], d["maxHz"], d["modes"].as_array().unwrap().len())).collect::<Vec<_>>().join("; "));
    let p = call(&c, "processes", json!({}));
    let p = p.as_array().unwrap();
    println!("PROCESOS {} protegidos {}", p.len(), p.iter().filter(|p| !p["protected"].is_null()).count());
    assert!(p.iter().any(|p| p["name"] == "lsass.exe" && !p["protected"].is_null()));
    std::thread::sleep(std::time::Duration::from_secs(4));
    let i = call(&c, "init", json!({}));
    let m = i["live"].as_array().unwrap().last().unwrap().clone();
    println!("MÉTRICAS {m}");
    assert!(m["cpu"]["usage"].is_number() && m["ramUsed"].as_u64().unwrap() > 0);
    for o in call(&c, "optimizations", json!({})).as_array().unwrap() {
        println!("OPT {:<16} {:<12} {}", o["id"].as_str().unwrap(), o["status"].as_str().unwrap(), o["incompatible"].as_str().unwrap_or(""));
    }
    println!("INICIO {}", call(&c, "startup", json!({})).as_array().unwrap().len());
    println!("DNS {}", call(&c, "dnsBenchmark", json!({})));
    println!("TEST DE RED {}", call(&c, "networkTest", json!({ "speed": true })));
    c.shutdown();
}

/// Aplica todas las optimizaciones compatibles y comprueba que restaurar deja los valores idénticos.
#[test]
fn aplica_y_restaura_en_windows() {
    if !enabled() {
        return;
    }
    let c = start();
    let opts = c.optimizations().unwrap();
    let mut changes: Vec<Change> = opts.iter().filter(|o| o.incompatible.is_none()).flat_map(|o| o.changes.clone()).collect();
    changes.extend(qos_changes("nexus-test.exe").unwrap());
    // Fuerza valores de partida distintos de los deseados para ejercitar la escritura.
    c.plat.write(&[(reg(Hive::Hkcu, GAMEBAR, "AutoGameModeEnabled"), Val::U32(0)), (reg(Hive::Hkcu, GAMEDVR, "HistoricalCaptureEnabled"), Val::U32(1))]).unwrap();
    let before: Vec<(Target, Val)> = changes.iter().map(|x| (x.target.clone(), c.plat.read(&x.target).unwrap())).collect();
    let reqs: Vec<Request> = opts
        .iter()
        .filter(|o| o.incompatible.is_none())
        .map(|o| Request { id: o.id.into(), label: o.title.into(), changes: o.changes.clone() })
        .chain([Request { id: "qos:nexus-test.exe".into(), label: "QoS".into(), changes: qos_changes("nexus-test.exe").unwrap() }])
        .collect();
    let mut total = 0;
    for o in engine::apply(&c.db, &c.plat, &reqs, None) {
        println!("APLICADO {:<24} cambios={} error={:?}", o.id, o.changed, o.error);
        assert!(o.error.is_none(), "{o:?}");
        total += o.changed;
    }
    assert!(total >= 13, "se esperaban cambios reales: {total}");
    for x in &changes {
        assert!(x.satisfied_by(&c.plat.read(&x.target).unwrap()), "{:?}", x.target);
    }
    println!("RESTAURADO {}", call(&c, "restoreDefaults", json!({})));
    for (t, v) in &before {
        assert_eq!(c.plat.read(t).unwrap(), *v, "{t:?}");
    }
    c.shutdown();
}

#[test]
fn dns_y_perfil_reversibles() {
    if !enabled() {
        return;
    }
    let c = start();
    let n = c.plat.network();
    let t = Target::Dns { iface: n.iface_guid.clone(), ipv6: false };
    let before = c.plat.read(&t).unwrap();
    call(&c, "setDns", json!({ "id": "cloudflare" }));
    assert_eq!(c.plat.read(&t).unwrap(), Val::Str("1.1.1.1,1.0.0.1".into()));
    let now = c.plat.network().dns;
    println!("DNS aplicado: {now:?}");
    assert!(now.contains(&"1.1.1.1".to_string()));
    call(&c, "setDns", json!({ "id": "google" }));
    call(&c, "restoreNetwork", json!({}));
    assert_eq!(c.plat.read(&t).unwrap(), before);

    let plan = c.plat.read(&Target::PowerScheme).unwrap();
    let s = call(&c, "startProfile", json!({ "profile": "max" }));
    println!("PERFIL notas={} eco={}", s["notes"], s["eco"].as_array().unwrap().len());
    call(&c, "stopProfile", json!({}));
    assert_eq!(c.plat.read(&Target::PowerScheme).unwrap(), plan);
    assert!(c.db.journal(true).unwrap().is_empty());
    c.shutdown();
}

/// Dibuja con Direct3D 11 por software a un ritmo conocido y comprueba los FPS que mide ETW.
#[test]
fn fps_medidos_por_etw() {
    if !enabled() {
        return;
    }
    let meter = Platform::fps(&nexus_boost_lib::platform::Native::new()).expect("sesión ETW");
    let frames = present_for(std::time::Duration::from_secs(6));
    let f = meter.read(std::process::id()).expect("sin eventos Present");
    let real = frames as f64 / 6.0;
    println!("FPS ETW={:.1} real={real:.1} 1%low={:?}", f.fps, f.low1);
    assert!((f.fps - real).abs() / real < 0.15, "ETW {} frente a {real}", f.fps);
}

fn present_for(d: std::time::Duration) -> u32 {
    use windows::core::w;
    use windows::Win32::Foundation::HMODULE;
    use windows::Win32::Graphics::Direct3D::*;
    use windows::Win32::Graphics::Direct3D11::*;
    use windows::Win32::Graphics::Dxgi::Common::*;
    use windows::Win32::Graphics::Dxgi::*;
    use windows::Win32::UI::WindowsAndMessaging::*;
    unsafe {
        let hwnd = CreateWindowExW(Default::default(), w!("STATIC"), w!("nexus"), WS_OVERLAPPEDWINDOW | WS_VISIBLE, 0, 0, 320, 240, None, None, None, None).unwrap();
        let desc = DXGI_SWAP_CHAIN_DESC {
            BufferDesc: DXGI_MODE_DESC { Width: 320, Height: 240, Format: DXGI_FORMAT_R8G8B8A8_UNORM, ..Default::default() },
            SampleDesc: DXGI_SAMPLE_DESC { Count: 1, Quality: 0 },
            BufferUsage: DXGI_USAGE_RENDER_TARGET_OUTPUT,
            BufferCount: 2,
            OutputWindow: hwnd,
            Windowed: true.into(),
            SwapEffect: DXGI_SWAP_EFFECT_FLIP_DISCARD,
            ..Default::default()
        };
        let mut sc = None;
        D3D11CreateDeviceAndSwapChain(None, D3D_DRIVER_TYPE_WARP, HMODULE::default(), Default::default(), None, D3D11_SDK_VERSION, Some(&desc), Some(&mut sc), None, None, None).unwrap();
        let sc = sc.unwrap();
        let (t, mut n) = (std::time::Instant::now(), 0);
        while t.elapsed() < d {
            sc.Present(0, DXGI_PRESENT(0)).unwrap();
            n += 1;
            std::thread::sleep(std::time::Duration::from_millis(15));
        }
        n
    }
}

#[test]
fn pantalla_inicio_y_procesos() {
    if !enabled() {
        return;
    }
    let c = start();
    let d = c.plat.displays().items.into_iter().next().expect("monitor");
    let other = *d.modes.iter().find(|m| **m != d.current).expect("otro modo");
    let t = Target::Display { device: d.device.clone() };
    let set = |keep: bool| {
        call(&c, "setDisplay", json!({ "device": d.device, "mode": other }));
        assert_eq!(c.plat.read(&t).unwrap(), Val::Mode(other));
        call(&c, "confirmDisplay", json!({ "keep": keep }));
    };
    set(false);
    assert_eq!(c.plat.read(&t).unwrap(), Val::Mode(d.current));
    set(true);
    assert_eq!(c.plat.read(&t).unwrap(), Val::Mode(other));
    println!("PANTALLA {:?} -> {other:?}", d.current);
    call(&c, "restoreDefaults", json!({}));
    assert_eq!(c.plat.read(&t).unwrap(), Val::Mode(d.current));
    let bad = json!({ "device": d.device, "mode": { "w": d.current.w, "h": d.current.h, "hz": 999 } });
    assert!(c.dispatch("setDisplay", bad).is_err());

    let item = c.plat.startup().into_iter().find(|i| i.enabled).expect("app de inicio");
    let on = || c.plat.startup().into_iter().find(|i| i.id == item.id).unwrap().enabled;
    call(&c, "setStartup", json!({ "id": item.id, "enabled": false }));
    assert!(!on());
    call(&c, "setStartup", json!({ "id": item.id, "enabled": true }));
    assert!(on());

    let exe = std::env::temp_dir().join("nexus-victima.exe");
    std::fs::copy(r"C:\Windows\System32\ping.exe", &exe).unwrap();
    // Se lanza a través de cmd: los hijos directos de NEXUS BOOST están protegidos.
    std::process::Command::new("cmd").args(["/c", "start", "/b", "", exe.to_str().unwrap(), "-n", "60", "127.0.0.1"]).stdout(std::process::Stdio::null()).status().unwrap();
    let find = || c.plat.processes().into_iter().find(|p| p.name == "nexus-victima.exe").map(|p| p.pid);
    let pid = find().expect("proceso de prueba");
    let kill = |name: &str| c.dispatch("closeProcess", json!({ "pid": pid, "name": name, "force": true }));
    assert!(kill("otro.exe").is_err());
    kill("nexus-victima.exe").unwrap();
    std::thread::sleep(std::time::Duration::from_millis(500));
    assert_eq!(find(), None);
    let lsass = c.plat.processes().into_iter().find(|p| p.name == "lsass.exe").unwrap();
    let e = c.dispatch("closeProcess", json!({ "pid": lsass.pid, "name": "lsass.exe", "force": true })).unwrap_err();
    println!("LSASS {e}");
    c.shutdown();
}

/// El proceso elevado escribe lo permitido y rechaza el lote entero si algo no lo está.
#[test]
fn proceso_auxiliar_elevado() {
    if !enabled() {
        return;
    }
    let p = nexus_boost_lib::platform::Native::new();
    let run = |b: &[(Target, Val)]| {
        let hex = hex_encode(&serde_json::to_vec(b).unwrap());
        std::process::Command::new(env!("CARGO_BIN_EXE_nexus-boost")).args(["--nexus-elevated", &hex]).status().unwrap().code()
    };
    let ok = reg(Hive::Hklm, TCPIP_QOS, "Do not use NLA");
    let evil = reg(Hive::Hklm, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Run", "x");
    let before = p.read(&ok).unwrap();
    assert_eq!(run(&[(ok.clone(), Val::Str("1".into())), (evil, Val::Str("calc.exe".into()))]), Some(3));
    assert_eq!(p.read(&ok).unwrap(), before);
    assert_eq!(run(&[(ok.clone(), Val::Str("1".into()))]), Some(0));
    assert_eq!(p.read(&ok).unwrap(), Val::Str("1".into()));
    assert_eq!(run(&[(ok.clone(), before.clone())]), Some(0));
    assert_eq!(p.read(&ok).unwrap(), before);
}
