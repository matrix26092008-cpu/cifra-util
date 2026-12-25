//! Núcleo de la aplicación, independiente de la interfaz: estado, bucles de fondo y API.
use crate::catalog::{self, Facts, Optimization};
use crate::change::*;
use crate::db::{Benchmark, Db, HistoryPoint};
use crate::engine::{self, Outcome, Request};
use crate::findings::{self, Finding};
use crate::model::*;
use crate::nettest::{self, Pinger, Window};
use crate::platform::{EcoState, FpsMeter, Native, Platform};
use crate::{games, overclock, procs, stats};
use serde::de::DeserializeOwned;
use serde::{Deserialize, Serialize};
use serde_json::{json, Value};
use std::collections::{HashMap, VecDeque};
use std::net::Ipv4Addr;
use std::path::PathBuf;
use std::sync::atomic::{AtomicBool, AtomicU32, AtomicU64, Ordering};
use std::sync::{Arc, Mutex, MutexGuard};
use std::time::{Duration, Instant};

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(rename_all = "camelCase", default)]
pub struct Settings {
    pub cpu_limit: f64,
    pub gpu_limit: f64,
    pub ping_enabled: bool,
    pub ping_target: String,
    pub interval_ms: u32,
    pub history_days: u32,
    pub alerts: bool,
    /// "off" | "balanced" | "gaming" | "max"
    pub auto_profile: String,
    pub keep_apps: Vec<String>,
}

impl Default for Settings {
    fn default() -> Self {
        Settings {
            cpu_limit: 90.0,
            gpu_limit: 85.0,
            ping_enabled: true,
            ping_target: "1.1.1.1".into(),
            interval_ms: 1000,
            history_days: 7,
            alerts: true,
            auto_profile: "off".into(),
            keep_apps: procs::DEFAULT_KEEP.iter().map(|s| s.to_string()).collect(),
        }
    }
}

impl Settings {
    pub fn validate(&self) -> R<()> {
        let range = |n: &str, v: f64, a: f64, b: f64| if v >= a && v <= b { Ok(()) } else { Err(format!("{n}: usa un valor entre {a} y {b}")) };
        range("Límite de CPU", self.cpu_limit, 60.0, 100.0)?;
        range("Límite de GPU", self.gpu_limit, 60.0, 95.0)?;
        range("Intervalo de lectura", self.interval_ms as f64, 500.0, 5000.0)?;
        range("Días de historial", self.history_days as f64, 1.0, 90.0)?;
        let ip: Ipv4Addr = self.ping_target.parse().map_err(|_| "El destino de ping debe ser una dirección IPv4")?;
        if ip.is_unspecified() || ip.is_multicast() || ip.is_broadcast() {
            return Err("El destino de ping no es válido".into());
        }
        if self.auto_profile != "off" && !catalog::PROFILES.contains(&self.auto_profile.as_str()) {
            return Err("Perfil automático no válido".into());
        }
        if self.keep_apps.len() > 200 || self.keep_apps.iter().any(|a| a.is_empty() || a.len() > 200) {
            return Err("Lista de aplicaciones no válida".into());
        }
        Ok(())
    }
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Session {
    pub id: String,
    pub profile: String,
    pub game: Option<String>,
    pub automatic: bool,
    pub started: i64,
    pub eco: Vec<EcoState>,
    pub notes: Vec<String>,
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct RunningGame {
    pub game: Game,
    pub pid: u32,
    pub exe: String,
}

struct Preview {
    token: u64,
    device: String,
    original: Mode,
    mode: Mode,
}

pub type Emit = Box<dyn Fn(&str, Value) + Send + Sync>;

pub struct Core {
    pub db: Db,
    pub plat: Native,
    pub dir: Option<PathBuf>,
    emit: Emit,
    hw: Hardware,
    settings: Mutex<Settings>,
    live: Mutex<VecDeque<Metrics>>,
    net: Mutex<NetMetrics>,
    games: Mutex<Option<(Instant, Vec<Game>)>>,
    running: Mutex<Option<RunningGame>>,
    session: Mutex<Option<Session>>,
    preview: Mutex<Option<Preview>>,
    fps: Mutex<Option<Box<dyn FpsMeter>>>,
    fps_error: Mutex<Option<String>>,
    /// Serializa todo lo que modifica el sistema.
    writing: Mutex<()>,
    /// Serializa la activación y desactivación de perfiles.
    switching: Mutex<()>,
    /// Partida en la que el usuario desactivó el perfil: no se reactiva solo.
    dismissed: AtomicU32,
    counter: AtomicU64,
    capturing: AtomicU32,
    pub hidden: AtomicBool,
    stop: AtomicBool,
}

fn lock<T>(m: &Mutex<T>) -> MutexGuard<'_, T> {
    m.lock().unwrap_or_else(|p| p.into_inner())
}

fn arg<T: DeserializeOwned>(a: &Value, k: &str) -> R<T> {
    serde_json::from_value(a.get(k).cloned().unwrap_or(Value::Null)).map_err(|e| format!("Parámetro «{k}» no válido: {e}"))
}

fn js<T: Serialize>(v: T) -> R<Value> {
    serde_json::to_value(v).map_err(|e| e.to_string())
}

pub fn is_network(t: &Target) -> bool {
    match t {
        Target::Dns { .. } => true,
        Target::Reg { path, .. } => path.starts_with(NET_CLASS) || path.starts_with(QOS) || path == TCPIP_QOS,
        Target::PowerSetting { sub, .. } => sub == SUB_WIFI,
        _ => false,
    }
}

const LINKS: [(&str, &str); 9] = [
    ("nvidia", "https://www.nvidia.com/es-es/software/nvidia-app/"),
    ("adrenalin", "https://www.amd.com/es/support/download/drivers.html"),
    ("intelgfx", "https://www.intel.com/content/www/us/en/download-center/home.html"),
    ("ryzenmaster", "https://www.amd.com/en/products/software/ryzen-master.html"),
    ("xtu", "https://www.intel.com/content/www/us/en/download/17881/intel-extreme-tuning-utility-intel-xtu.html"),
    ("afterburner", "https://www.msi.com/Landing/afterburner/graphics-cards"),
    ("lhm", "https://github.com/LibreHardwareMonitor/LibreHardwareMonitor"),
    ("win-graphics", "ms-settings:display-advancedgraphics"),
    ("win-display", "ms-settings:display-advanced"),
];

impl Core {
    pub fn new(dir: Option<PathBuf>, emit: Emit) -> R<Arc<Core>> {
        if let Some(d) = &dir {
            std::fs::create_dir_all(d).map_err(|e| format!("No se pudo crear la carpeta de datos: {e}"))?;
        }
        let db = Db::open(dir.as_ref().map(|d| d.join("nexus.db")).as_deref())?;
        let settings = db.get::<Settings>("settings").filter(|s| s.validate().is_ok()).unwrap_or_default();
        let plat = Native::new();
        let hw = plat.hardware();
        let core = Core {
            db,
            plat,
            dir,
            emit,
            hw,
            settings: Mutex::new(settings),
            live: Default::default(),
            net: Default::default(),
            games: Default::default(),
            running: Default::default(),
            session: Default::default(),
            preview: Default::default(),
            fps: Default::default(),
            fps_error: Default::default(),
            writing: Default::default(),
            switching: Default::default(),
            dismissed: AtomicU32::new(0),
            counter: AtomicU64::new(now() as u64),
            capturing: AtomicU32::new(0),
            hidden: AtomicBool::new(false),
            stop: AtomicBool::new(false),
        };
        core.recover();
        Ok(Arc::new(core))
    }

    /// Si la aplicación se cerró mal con un perfil activo, deja el equipo como estaba.
    fn recover(&self) {
        let _ = engine::recover(&self.db, &self.plat);
        if let Some(s) = self.db.get::<Option<Session>>("session").flatten() {
            self.db.log("warning", "session", "Cierre inesperado con un perfil activo: se restauran sus ajustes");
            self.undo_session(&s);
        }
    }

    pub fn spawn(self: &Arc<Self>) {
        for (name, f) in [("metrics", Core::metrics_loop as fn(&Core)), ("ping", Core::ping_loop), ("games", Core::games_loop)] {
            let c = self.clone();
            let _ = std::thread::Builder::new().name(name.into()).spawn(move || f(&c));
        }
    }

    pub fn shutdown(&self) {
        self.stop.store(true, Ordering::Relaxed);
        if let Some(p) = lock(&self.preview).take() {
            let _ = self.plat.preview_mode(&p.device, None);
        }
        let _ = self.stop_session();
        lock(&self.fps).take();
    }

    fn settings(&self) -> Settings {
        lock(&self.settings).clone()
    }

    fn sleep(&self, ms: u64) -> bool {
        let end = Instant::now() + Duration::from_millis(ms);
        while Instant::now() < end {
            if self.stop.load(Ordering::Relaxed) {
                return false;
            }
            std::thread::sleep(end.saturating_duration_since(Instant::now()).min(Duration::from_millis(200)));
        }
        !self.stop.load(Ordering::Relaxed)
    }

    // ---------- Bucles de fondo

    fn metrics_loop(&self) {
        let mut sampler = self.plat.sampler();
        let mut acc: Vec<Metrics> = vec![];
        let mut hz: Option<(Instant, Option<f64>)> = None;
        let mut since = Instant::now();
        let mut hot: HashMap<&'static str, (u32, Option<Instant>)> = HashMap::new();
        let _ = self.db.prune(self.settings().history_days);
        loop {
            let s = self.settings();
            // En segundo plano se lee menos, salvo mientras se mide.
            let idle = self.hidden.load(Ordering::Relaxed) && self.capturing.load(Ordering::Relaxed) == 0;
            if !self.sleep(if idle { s.interval_ms.max(3000) } else { s.interval_ms } as u64) {
                return;
            }
            let mut m = sampler.sample();
            m.net = lock(&self.net).clone();
            if hz.as_ref().is_none_or(|(t, _)| t.elapsed() > Duration::from_secs(15)) {
                let d = self.plat.displays();
                hz = Some((Instant::now(), d.items.iter().find(|d| d.primary).map(|d| d.exact_hz.unwrap_or(d.current.hz as f64))));
            }
            m.hz = hz.as_ref().and_then(|h| h.1);
            if let Some(g) = lock(&self.running).as_ref() {
                m.fps = lock(&self.fps).as_ref().and_then(|f| f.read(g.pid)).map(|f| Fps { process: g.exe.clone(), ..f });
            }
            if s.alerts {
                self.alerts(&m, &s, &mut hot);
            }
            {
                let mut l = lock(&self.live);
                l.push_back(m.clone());
                while l.len() > 600 {
                    l.pop_front();
                }
            }
            if !self.hidden.load(Ordering::Relaxed) {
                (self.emit)("metrics", js(&m).unwrap_or_default());
            }
            acc.push(m);
            if since.elapsed() >= Duration::from_secs(10) {
                let _ = self.db.history_add(&summarize(&acc));
                acc.clear();
                since = Instant::now();
            }
        }
    }

    /// Avisa tras varias lecturas seguidas y no repite el mismo aviso en 5 minutos.
    fn alerts(&self, m: &Metrics, s: &Settings, st: &mut HashMap<&'static str, (u32, Option<Instant>)>) {
        let gpu = m.gpus.iter().filter_map(|g| g.temp).fold(0.0, f64::max);
        let gaming = lock(&self.running).is_some();
        let ram = if m.ram_total > 0 { m.ram_used as f64 * 100.0 / m.ram_total as f64 } else { 0.0 };
        let checks = [
            ("cpu_temp", m.cpu.temp.is_some_and(|t| t >= s.cpu_limit), 5, format!("Temperatura de CPU elevada: {:.0} °C", m.cpu.temp.unwrap_or(0.0))),
            ("gpu_temp", gpu >= s.gpu_limit, 5, format!("Temperatura de GPU elevada: {gpu:.0} °C")),
            ("cpu_use", !gaming && m.cpu.usage.is_some_and(|u| u >= 90.0), 60, "La CPU lleva un rato por encima del 90 % sin ningún juego abierto".to_string()),
            ("ram_use", ram >= 95.0, 20, format!("Memoria casi agotada: {ram:.0} %")),
        ];
        for (k, bad, need, msg) in checks {
            let e = st.entry(k).or_default();
            e.0 = if bad { e.0 + 1 } else { 0 };
            if e.0 >= need && e.1.is_none_or(|t| t.elapsed() > Duration::from_secs(300)) {
                e.1 = Some(Instant::now());
                self.db.log("warning", "alert", &msg);
                (self.emit)("alert", json!({ "message": msg }));
            }
        }
    }

    fn ping_loop(&self) {
        let (mut p, mut w, mut target) = (Pinger::default(), Window::default(), String::new());
        loop {
            let s = self.settings();
            if !s.ping_enabled {
                *lock(&self.net) = NetMetrics::default();
                w = Window::default();
                if !self.sleep(2000) {
                    return;
                }
                continue;
            }
            if target != s.ping_target {
                (p, w, target) = (Pinger::default(), Window::default(), s.ping_target.clone());
            }
            if let Ok(ip) = target.parse() {
                let tcp = p.method();
                let r = p.ping(&self.plat, ip);
                if tcp == p.method() {
                    w.push(r);
                } else {
                    // La red bloquea ICMP: los fallos anteriores no eran pérdida de paquetes.
                    w = Window::default();
                }
                let rtts = w.rtts();
                *lock(&self.net) = NetMetrics { target: target.clone(), method: p.method().into(), ping: r, jitter: stats::jitter(&rtts), loss: w.loss() };
            }
            if !self.sleep(if self.hidden.load(Ordering::Relaxed) { 5000 } else { 2000 }) {
                return;
            }
        }
    }

    fn games_loop(&self) {
        let mut gone = 0;
        loop {
            let games = self.games(false);
            let found = if games.is_empty() { None } else { games::running(&games, &self.plat.processes()) };
            let found = found.map(|(game, pid, exe)| RunningGame { game, pid, exe });
            let was = lock(&self.running).clone();
            if found.as_ref().map(|g| g.pid) != was.as_ref().map(|g| g.pid) {
                *lock(&self.running) = found.clone();
                (self.emit)("game", js(&found).unwrap_or_default());
            }
            self.update_fps(found.is_some());
            match &found {
                Some(g) => {
                    gone = 0;
                    self.on_game(g);
                }
                None => {
                    gone += 1;
                    // Dos lecturas seguidas: algunos lanzadores reinician el proceso del juego.
                    if gone >= 2 && lock(&self.session).as_ref().is_some_and(|s| s.game.is_some()) {
                        let _ = self.stop_session();
                    }
                }
            }
            if !self.sleep(5000) {
                return;
            }
        }
    }

    fn update_fps(&self, active: bool) {
        let mut f = lock(&self.fps);
        if active && self.hw.elevated && f.is_none() && lock(&self.fps_error).is_none() {
            match self.plat.fps() {
                Ok(m) => *f = Some(m),
                Err(e) => {
                    self.db.log("error", "fps", &e);
                    *lock(&self.fps_error) = Some(e);
                }
            }
        } else if !active {
            *f = None;
            *lock(&self.fps_error) = None;
        }
    }

    fn on_game(&self, g: &RunningGame) {
        let auto = self.settings().auto_profile;
        let cur = lock(&self.session).clone();
        match cur {
            None if auto != "off" && self.dismissed.load(Ordering::Relaxed) != g.pid => {
                if let Err(e) = self.start_session(&auto, true) {
                    self.db.log("error", "session", &e);
                }
            }
            // Un perfil iniciado a mano queda ligado al primer juego que se abra.
            Some(s) if s.game.is_none() => {
                let _s = lock(&self.switching);
                if lock(&self.session).as_ref().map(|x| &x.id) != Some(&s.id) {
                    return; // Se desactivó mientras tanto.
                }
                let eco = if catalog::profile_eco(&s.profile) { self.eco(Some(g)) } else { vec![] };
                let mut l = lock(&self.session);
                if let Some(s) = l.as_mut() {
                    s.game = Some(g.game.name.clone());
                    s.eco.extend(eco);
                    let _ = self.db.set("session", &Some(&*s));
                    (self.emit)("session", js(&*s).unwrap_or_default());
                }
            }
            _ => {}
        }
    }

    // ---------- Datos

    fn games(&self, refresh: bool) -> Vec<Game> {
        let mut g = lock(&self.games);
        if refresh || g.as_ref().is_none_or(|(t, _)| t.elapsed() > Duration::from_secs(600)) {
            let mut v = self.plat.games();
            v.extend(self.db.get::<Vec<Game>>("custom_games").unwrap_or_default());
            *g = Some((Instant::now(), v));
        }
        g.as_ref().map(|(_, v)| v.clone()).unwrap_or_default()
    }

    fn last(&self) -> Metrics {
        // Recién arrancada la aplicación aún no hay lecturas: se espera a la primera.
        for _ in 0..30 {
            if let Some(m) = lock(&self.live).back() {
                return m.clone();
            }
            std::thread::sleep(Duration::from_millis(100));
        }
        Metrics::default()
    }

    fn hot(&self, m: &Metrics) -> bool {
        let s = self.settings();
        m.cpu.temp.is_some_and(|t| t >= s.cpu_limit) || m.gpus.iter().any(|g| g.thermal_limit || g.temp.is_some_and(|t| t >= s.gpu_limit))
    }

    fn facts(&self) -> Facts {
        let m = self.last();
        let d = self.plat.displays();
        Facts {
            hw: self.hw.clone(),
            power: self.plat.power(),
            net: self.plat.network(),
            on_battery: m.on_battery,
            hot: self.hot(&m),
            windows_vrr: d.windows_vrr,
            vrr_capable: d.items.iter().filter_map(|d| d.edid.as_ref()).any(|e| e.freesync.is_some() || e.hdmi_vrr.is_some() || (e.continuous && e.range_hz.is_some_and(|(a, b)| b >= a * 2))),
        }
    }

    pub fn optimizations(&self) -> R<Vec<Optimization>> {
        let mut v = catalog::build(&self.facts());
        let ours: Vec<String> = self.db.journal(true)?.into_iter().map(|e| e.opt_id).collect();
        catalog::annotate(&mut v, &ours, |t| engine::Backend::read(&self.plat, t));
        Ok(v)
    }

    /// Procesos con su % de CPU, medido entre dos lecturas.
    fn processes(&self) -> Vec<Process> {
        let (a, t) = (self.plat.processes(), Instant::now());
        std::thread::sleep(Duration::from_millis(700));
        let mut b = self.plat.processes();
        let total = t.elapsed().as_nanos() as f64 / 100.0 * self.hw.cpu.threads.max(1) as f64;
        let old: HashMap<(u32, u64), u64> = a.into_iter().map(|p| ((p.pid, p.started), p.cpu_time)).collect();
        for p in &mut b {
            if let Some(o) = old.get(&(p.pid, p.started)) {
                p.cpu = p.cpu_time.saturating_sub(*o) as f64 * 100.0 / total;
            }
        }
        b.sort_by(|a, b| b.cpu.total_cmp(&a.cpu).then(b.mem.cmp(&a.mem)));
        b
    }

    fn findings(&self, m: &Metrics, net: &Network, d: &Displays, p: &[Process]) -> Vec<Finding> {
        let s = self.settings();
        findings::detect(&findings::Input {
            hw: &self.hw,
            net,
            displays: d,
            metrics: m,
            procs: p,
            cpu_limit: s.cpu_limit,
            gpu_limit: s.gpu_limit,
            this_year: 1970 + (now() / 31_556_952) as i32,
        })
    }

    // ---------- Medición

    fn capture(&self, label: &str, seconds: u32) -> R<Benchmark> {
        struct Guard<'a>(&'a AtomicU32);
        impl Drop for Guard<'_> {
            fn drop(&mut self) {
                self.0.fetch_sub(1, Ordering::Relaxed);
            }
        }
        self.capturing.fetch_add(1, Ordering::Relaxed);
        let _g = Guard(&self.capturing);
        let start = now();
        let s = self.settings();
        let ping = match s.ping_target.parse::<Ipv4Addr>() {
            Ok(ip) if s.ping_enabled => {
                let t = Instant::now();
                let (v, _) = nettest::series(&self.plat, ip, seconds as usize * 3, 250);
                self.sleep((seconds as u64 * 1000).saturating_sub(t.elapsed().as_millis() as u64));
                v.into_iter().flatten().collect()
            }
            _ => {
                self.sleep(seconds as u64 * 1000);
                vec![]
            }
        };
        let live: Vec<Metrics> = lock(&self.live).iter().filter(|m| m.ts >= start).cloned().collect();
        // Los FPS se promedian en ventanas de 2 s y el 1 % low en ventanas de 10 s:
        // se toman lecturas separadas para que las muestras sean independientes.
        let spaced = |gap: i64, f: &dyn Fn(&Fps) -> Option<f64>| {
            let mut next = 0;
            let mut v = vec![];
            for m in &live {
                if let Some(x) = m.fps.as_ref().filter(|_| m.ts >= next).and_then(f) {
                    v.push(x);
                    next = m.ts + gap;
                }
            }
            v
        };
        let gpu = |f: &dyn Fn(&GpuMetrics) -> Option<f64>| live.iter().filter_map(|m| m.gpus.iter().filter_map(f).max_by(f64::total_cmp)).collect::<Vec<_>>();
        let mut b = Benchmark {
            id: 0,
            ts: start,
            label: label.chars().take(80).collect(),
            game: lock(&self.running).as_ref().map(|g| g.game.name.clone()),
            seconds,
            cpu: live.iter().filter_map(|m| m.cpu.usage).collect(),
            gpu: gpu(&|g| g.usage),
            ram_mb: live.iter().map(|m| m.ram_used as f64 / 1048576.0).collect(),
            cpu_temp: live.iter().filter_map(|m| m.cpu.temp).collect(),
            gpu_temp: gpu(&|g| g.temp),
            ping,
            fps: spaced(3, &|f| Some(f.fps)),
            low1: spaced(10, &|f| f.low1),
        };
        self.db.benchmark_add(&mut b)?;
        Ok(b)
    }

    // ---------- Cambios

    fn requests(&self, ids: &[String]) -> R<Vec<Request>> {
        let opts = self.optimizations()?;
        ids.iter()
            .map(|id| {
                let o = opts.iter().find(|o| o.id == id).ok_or_else(|| format!("Optimización desconocida: {id}"))?;
                match &o.incompatible {
                    Some(e) => Err(format!("{}: {e}", o.title)),
                    None => Ok(Request { id: o.id.into(), label: o.title.into(), changes: o.changes.clone() }),
                }
            })
            .collect()
    }

    fn apply(&self, reqs: &[Request], session: Option<&str>) -> Vec<Outcome> {
        let _w = lock(&self.writing);
        engine::apply(&self.db, &self.plat, reqs, session)
    }

    fn apply_one(&self, id: String, label: String, changes: Vec<Change>) -> R<Value> {
        let o = self.apply(&[Request { id, label, changes }], None).remove(0);
        match o.error {
            Some(e) => Err(e),
            None => js(o),
        }
    }

    fn revert(&self, pick: impl Fn(&crate::db::JournalEntry) -> bool, force: bool) -> R<engine::RevertReport> {
        let _w = lock(&self.writing);
        engine::revert(&self.db, &self.plat, pick, force)
    }

    fn eco(&self, game: Option<&RunningGame>) -> Vec<EcoState> {
        let ps = self.plat.processes();
        let keep = self.settings().keep_apps;
        procs::eco_candidates(&ps, game.map(|g| g.pid), game.map(|g| g.game.path.as_str()), &keep).into_iter().filter_map(|p| self.plat.eco_on(p)).collect()
    }

    fn start_session(&self, profile: &str, automatic: bool) -> R<Session> {
        if !catalog::PROFILES.contains(&profile) {
            return Err("Perfil desconocido".into());
        }
        if !self.hw.can_optimize {
            return Err("Los perfiles solo están disponibles en Windows".into());
        }
        let _s = lock(&self.switching);
        if self.stop.load(Ordering::Relaxed) {
            return Err("La aplicación se está cerrando".into());
        }
        self.end_session()?;
        let f = self.facts();
        let opts = self.optimizations()?;
        let mut notes = vec![];
        let mut reqs = vec![];
        for o in opts.iter().filter(|o| catalog::profile_ids(profile).contains(&o.id)) {
            if let Some(e) = &o.incompatible {
                notes.push(format!("{}: omitido. {e}", o.title));
            } else if o.id.starts_with("power.") && (f.on_battery || f.hot) {
                notes.push(format!("{}: omitido por {}.", o.title, if f.hot { "temperatura alta" } else { "uso de batería" }));
            } else {
                reqs.push(Request { id: o.id.into(), label: o.title.into(), changes: o.changes.clone() });
            }
        }
        let running = lock(&self.running).clone();
        let mut s = Session {
            id: format!("s{}", self.counter.fetch_add(1, Ordering::Relaxed)),
            profile: profile.into(),
            game: running.as_ref().map(|g| g.game.name.clone()),
            automatic,
            started: now(),
            eco: vec![],
            notes,
        };
        // Se guarda antes de tocar nada: si el proceso muere, el siguiente arranque lo deshace.
        self.db.set("session", &Some(&s))?;
        for o in self.apply(&reqs, Some(&s.id)) {
            if let Some(e) = o.error {
                s.notes.push(format!("{}: {e}", o.label));
            }
        }
        if catalog::profile_eco(profile) {
            s.eco = self.eco(running.as_ref());
        }
        self.db.set("session", &Some(&s))?;
        *lock(&self.session) = Some(s.clone());
        self.db.log("info", "session", &format!("Perfil {} activado{}", profile.to_uppercase(), s.game.as_ref().map(|g| format!(" para {g}")).unwrap_or_default()));
        (self.emit)("session", js(&s)?);
        Ok(s)
    }

    fn undo_session(&self, s: &Session) -> Option<engine::RevertReport> {
        s.eco.iter().for_each(|e| self.plat.eco_restore(e));
        let r = self.revert(|e| e.session.is_some(), false);
        // Con error, las entradas siguen vigentes en el diario y RESTORE DEFAULTS puede reintentarlo.
        let _ = self.db.set("session", &None::<Session>);
        r.ok()
    }

    fn stop_session(&self) -> R<()> {
        let _s = lock(&self.switching);
        self.end_session()
    }

    fn end_session(&self) -> R<()> {
        let Some(s) = lock(&self.session).take() else { return Ok(()) };
        let r = self.undo_session(&s);
        self.db.log("info", "session", &format!("Perfil {} desactivado y ajustes restaurados", s.profile.to_uppercase()));
        (self.emit)("session", Value::Null);
        r.map(|_| ()).ok_or_else(|| "Algunos ajustes del perfil no se pudieron restaurar; usa RESTORE DEFAULTS".into())
    }

    fn preview_display(self: &Arc<Self>, device: String, mode: Mode) -> R<Value> {
        let d = self.plat.displays();
        let cur = d.items.iter().find(|d| d.device == device).ok_or("Monitor no conectado")?;
        if !cur.modes.contains(&mode) {
            return Err("El monitor no admite ese modo".into());
        }
        let mut p = lock(&self.preview);
        if p.is_some() {
            return Err("Confirma o descarta primero el cambio pendiente".into());
        }
        self.plat.preview_mode(&device, Some(mode))?;
        let token = self.counter.fetch_add(1, Ordering::Relaxed);
        *p = Some(Preview { token, device, original: cur.current, mode });
        drop(p);
        let c = self.clone();
        std::thread::spawn(move || {
            std::thread::sleep(Duration::from_secs(15));
            let mut p = lock(&c.preview);
            if p.as_ref().is_some_and(|p| p.token == token) {
                let p = p.take().unwrap();
                let _ = c.plat.preview_mode(&p.device, None);
                (c.emit)("display-reverted", Value::Null);
            }
        });
        Ok(json!({ "seconds": 15 }))
    }

    fn confirm_display(&self, keep: bool) -> R<Value> {
        let p = lock(&self.preview).take().ok_or("No hay ningún cambio de pantalla pendiente")?;
        self.plat.preview_mode(&p.device, None)?;
        if !keep {
            return Ok(Value::Null);
        }
        let mut c = Change::new(Target::Display { device: p.device }, Val::Mode(p.mode));
        c.original = Some(Val::Mode(p.original));
        self.apply_one("display.mode".into(), format!("Pantalla a {}×{} · {} Hz", p.mode.w, p.mode.h, p.mode.hz), vec![c])
    }

    fn set_dns(&self, id: &str, custom: Option<String>) -> R<Value> {
        let net = self.plat.network();
        if !net.connected || !is_guid(&net.iface_guid) {
            return Err("No hay ningún adaptador de red activo".into());
        }
        let (label, v4, v6) = match id {
            "auto" => ("DNS automático (router)".to_string(), String::new(), Some(String::new())),
            "custom" => {
                let c = custom.unwrap_or_default().split([',', ' ']).filter(|s| !s.is_empty()).collect::<Vec<_>>().join(",");
                if c.is_empty() || !valid_dns(&c, false) {
                    return Err("Escribe una o dos direcciones IPv4 válidas separadas por comas".into());
                }
                (format!("DNS personalizado {c}"), c, None)
            }
            _ => {
                let p = nettest::DNS_PROVIDERS.iter().find(|p| p.id == id).ok_or("Proveedor DNS desconocido")?;
                (format!("DNS de {}", p.name), p.v4.into(), Some(p.v6.to_string()))
            }
        };
        let iface = net.iface_guid.clone();
        let mut ch = vec![Change::new(Target::Dns { iface: iface.clone(), ipv6: false }, Val::Str(v4))];
        // IPv6 solo se toca si la red ya reparte DNS IPv6; nunca se desactiva.
        if let Some(v6) = v6.filter(|v| net.has_ipv6_dns || v.is_empty()) {
            ch.push(Change::new(Target::Dns { iface, ipv6: true }, Val::Str(v6)));
        }
        self.apply_one("net.dns".into(), label, ch)
    }

    fn set_startup(&self, id: &str, on: bool) -> R<Value> {
        let item = self.plat.startup().into_iter().find(|i| i.id == id).ok_or("La aplicación de inicio ya no existe")?;
        let mut it = id.splitn(3, '|');
        let (hive, sub, name) = (it.next().unwrap_or(""), it.next().unwrap_or(""), it.next().unwrap_or(""));
        let t = reg(if hive == "HKLM" { Hive::Hklm } else { Hive::Hkcu }, &format!(r"{STARTUP}\{sub}"), name);
        let opt = format!("startup:{id}");
        if on && self.db.journal(true)?.iter().any(|e| e.opt_id == opt) {
            return js(self.revert(|e| e.opt_id == opt, true)?);
        }
        let mut b = vec![if on { 2u8 } else { 3 }, 0, 0, 0];
        // Fecha de desactivación en formato FILETIME, como hace Windows.
        b.extend(if on { 0u64 } else { (now() as u64 + 11_644_473_600) * 10_000_000 }.to_le_bytes());
        self.apply_one(opt, format!("{} el inicio de {}", if on { "Activar" } else { "Desactivar" }, item.name), vec![Change::new(t, Val::Bin(b))])
    }

    fn step(&self, id: &str, detail: String) {
        (self.emit)("autoboost", json!({ "id": id, "detail": detail }));
    }

    fn analyze(&self) -> R<Value> {
        let hw = &self.hw;
        self.step("os", hw.os.clone());
        self.step("cpu", format!("{} · {} núcleos / {} hilos", hw.cpu.model, hw.cpu.cores, hw.cpu.threads));
        let or = |s: String| if s.is_empty() { "No se ha detectado".to_string() } else { s };
        self.step("gpu", or(hw.gpus.iter().map(|g| g.model.clone()).collect::<Vec<_>>().join(" + ")));
        self.step("ram", format!("{:.0} GB", hw.ram.total_bytes as f64 / 1073741824.0));
        let net = self.plat.network();
        self.step("net", if net.connected { net.adapter.clone() } else { "Sin conexión".into() });
        let d = self.plat.displays();
        self.step("display", or(d.items.iter().map(|d| format!("{} a {} Hz", d.name, d.current.hz)).collect::<Vec<_>>().join(" · ")));
        let ps = self.processes();
        self.step("procs", format!("{} procesos", ps.len()));
        let base = self.capture("Auto Boost · antes", 8)?;
        let m = self.last();
        let t = |v: Option<f64>| v.map_or("sin sensor".into(), |t| format!("{t:.0} °C"));
        self.step("temps", format!("CPU {} · GPU {}", t(m.cpu.temp), t(m.gpus.iter().filter_map(|g| g.temp).max_by(f64::total_cmp))));
        let f = self.findings(&m, &net, &d, &ps);
        self.step("findings", format!("{} aviso(s)", f.len()));
        let o = self.optimizations()?;
        self.step("optimizations", format!("{} recomendada(s)", o.iter().filter(|o| o.status == "recommended").count()));
        self.db.log("info", "autoboost", &format!("Análisis completado: {} aviso(s)", f.len()));
        Ok(json!({ "findings": f, "optimizations": o, "baseline": base.id }))
    }

    fn boost(&self, ids: Vec<String>, baseline: i64) -> R<Value> {
        let reqs = self.requests(&ids)?;
        let out = self.apply(&reqs, None);
        let changed = out.iter().map(|o| o.changed).sum::<usize>();
        let opts = self.optimizations()?;
        let restart = opts.iter().any(|o| o.restart.is_some() && out.iter().any(|x| x.id == o.id && x.changed > 0));
        let comparison = if changed > 0 {
            self.step("measure", "Midiendo de nuevo".into());
            std::thread::sleep(Duration::from_secs(2));
            let after = self.capture("Auto Boost · después", 8)?;
            Some(self.compare(baseline, after.id)?)
        } else {
            None
        };
        Ok(json!({ "outcomes": out, "comparison": comparison, "restart": restart, "optimizations": opts }))
    }

    fn compare(&self, a: i64, b: i64) -> R<Vec<stats::Comparison>> {
        let all = self.db.benchmarks()?;
        let get = |id| all.iter().find(|b| b.id == id).ok_or("Medición no encontrada");
        Ok(compare(get(a)?, get(b)?))
    }

    // ---------- API

    pub fn dispatch(self: &Arc<Self>, method: &str, a: Value) -> R<Value> {
        match method {
            "init" => js(json!({
                "hardware": self.hw,
                "settings": self.settings(),
                "session": *lock(&self.session),
                "game": *lock(&self.running),
                "live": *lock(&self.live),
            })),
            "network" => js(self.plat.network()),
            "displays" => js(self.plat.displays()),
            "optimizations" => js(self.optimizations()?),
            "health" => {
                let m = self.last();
                js(self.findings(&m, &self.plat.network(), &self.plat.displays(), &[]))
            }
            "analyze" => self.analyze(),
            "boost" => self.boost(arg(&a, "ids")?, arg(&a, "baseline")?),
            "apply" => {
                let ids: Vec<String> = arg(&a, "ids")?;
                js(self.apply(&self.requests(&ids)?, None))
            }
            "revert" => {
                let id: String = arg(&a, "id")?;
                js(self.revert(|e| e.opt_id == id && e.session.is_none(), true)?)
            }
            "restoreDefaults" => {
                let _ = self.stop_session();
                js(self.revert(|_| true, true)?)
            }
            "restoreNetwork" => js(self.revert(|e| is_network(&e.target), true)?),
            "journal" => js(self.db.journal(false)?),
            "events" => js(self.db.events(200)?),
            "processes" => js(self.processes()),
            "closeProcess" => {
                let (pid, name, force): (u32, String, bool) = (arg(&a, "pid")?, arg(&a, "name")?, arg(&a, "force")?);
                let p = self.plat.processes().into_iter().find(|p| p.pid == pid && p.name == name).ok_or("El proceso ya no existe")?;
                if let Some(r) = p.protected {
                    return Err(format!("No se puede cerrar {name}: {r}"));
                }
                self.plat.close(pid, p.started, force)?;
                self.db.log("info", "process", &format!("Cerrado por el usuario: {name}"));
                Ok(Value::Null)
            }
            "startup" => js(self.plat.startup()),
            "setStartup" => self.set_startup(&arg::<String>(&a, "id")?, arg(&a, "enabled")?),
            "networkTest" => {
                let (net, s) = (self.plat.network(), self.settings());
                if !net.connected {
                    return Err("Sin conexión a Internet".into());
                }
                let t = nettest::full(&self.plat, s.ping_target.parse().map_err(|_| "Destino no válido")?, net.gateway.and_then(|g| g.parse().ok()), arg(&a, "speed")?, |x| {
                    (self.emit)("nettest", json!({ "step": x }))
                });
                let mut h: Vec<Value> = self.db.get("nettests").unwrap_or_default();
                h.insert(0, js(&t)?);
                h.truncate(20);
                self.db.set("nettests", &h)?;
                js(t)
            }
            "networkTests" => js(self.db.get::<Vec<Value>>("nettests").unwrap_or_default()),
            "dnsBenchmark" => js(nettest::dns_benchmark(&self.plat.network().dns)),
            "setDns" => self.set_dns(&arg::<String>(&a, "id")?, arg(&a, "custom")?),
            "setDisplay" => self.preview_display(arg(&a, "device")?, arg(&a, "mode")?),
            "confirmDisplay" => self.confirm_display(arg(&a, "keep")?),
            "games" => js(self.games(arg(&a, "refresh")?)),
            "addGame" => {
                let path: String = arg(&a, "path")?;
                let p = path.trim().trim_matches('"').to_string();
                let file = p.rsplit(['\\', '/']).next().unwrap_or("").to_string();
                if !valid_exe_name(&file) || !std::path::Path::new(&p).is_file() {
                    return Err("Indica la ruta completa de un archivo .exe que exista".into());
                }
                let mut v: Vec<Game> = self.db.get("custom_games").unwrap_or_default();
                if !v.iter().any(|g| games::norm(&g.path) == games::norm(&p)) {
                    v.push(Game { id: format!("custom:{}", games::norm(&p)), name: file[..file.len() - 4].into(), source: "Manual".into(), path: p });
                    self.db.set("custom_games", &v)?;
                }
                js(self.games(true))
            }
            "removeGame" => {
                let id: String = arg(&a, "id")?;
                let mut v: Vec<Game> = self.db.get("custom_games").unwrap_or_default();
                v.retain(|g| g.id != id);
                self.db.set("custom_games", &v)?;
                js(self.games(true))
            }
            "setQos" => {
                let exe: String = arg(&a, "exe")?;
                let opt = format!("qos:{}", exe.to_lowercase());
                if arg(&a, "on")? {
                    self.apply_one(opt, format!("Prioridad de red para {exe}"), qos_changes(&exe)?)
                } else {
                    js(self.revert(|e| e.opt_id == opt, true)?)
                }
            }
            "qos" => js(self.db.journal(true)?.iter().filter_map(|e| e.opt_id.strip_prefix("qos:").map(String::from)).collect::<std::collections::BTreeSet<_>>()),
            "startProfile" => js(self.start_session(&arg::<String>(&a, "profile")?, false)?),
            "stopProfile" => {
                self.dismissed.store(lock(&self.running).as_ref().map_or(0, |g| g.pid), Ordering::Relaxed);
                js(self.stop_session()?)
            }
            "fpsStatus" => Ok(json!({ "elevated": self.hw.elevated, "active": lock(&self.fps).is_some(), "error": *lock(&self.fps_error) })),
            "overclock" => js(overclock::assess(&self.hw)),
            "tools" => js(self.plat.tools()),
            "openLink" => {
                let id: String = arg(&a, "id")?;
                let url = LINKS.iter().find(|(i, _)| *i == id).ok_or("Enlace desconocido")?.1;
                self.plat.open_url(url).map(|_| Value::Null)
            }
            "history" => js(self.db.history(arg::<u32>(&a, "minutes")?.clamp(5, 60 * 24 * 90))?),
            "capture" => js(self.capture(&arg::<String>(&a, "label")?, arg::<u32>(&a, "seconds")?.clamp(10, 120))?),
            "benchmarks" => js(self.db.benchmarks()?),
            "deleteBenchmark" => js(self.db.benchmark_delete(arg(&a, "id")?)?),
            "compare" => js(self.compare(arg(&a, "before")?, arg(&a, "after")?)?),
            "setSettings" => {
                let s: Settings = arg(&a, "settings")?;
                s.validate()?;
                self.db.set("settings", &s)?;
                *lock(&self.settings) = s.clone();
                js(s)
            }
            "exportBackup" => {
                let dir = self.dir.clone().ok_or("Sin carpeta de datos")?.join("backups");
                std::fs::create_dir_all(&dir).map_err(|e| e.to_string())?;
                let f = dir.join(format!("nexus-backup-{}.json", now()));
                let j = json!({ "created": now(), "hardware": self.hw, "settings": self.settings(), "journal": self.db.journal(false)? });
                std::fs::write(&f, serde_json::to_vec_pretty(&j).map_err(|e| e.to_string())?).map_err(|e| format!("No se pudo guardar: {e}"))?;
                js(f.to_string_lossy())
            }
            _ => Err(format!("Método desconocido: {method}")),
        }
    }
}

fn summarize(v: &[Metrics]) -> HistoryPoint {
    let avg = |f: &dyn Fn(&Metrics) -> Option<f64>| stats::mean(&v.iter().filter_map(f).collect::<Vec<_>>());
    let gmax = |m: &Metrics, f: fn(&GpuMetrics) -> Option<f64>| m.gpus.iter().filter_map(f).max_by(f64::total_cmp);
    HistoryPoint {
        ts: now(),
        cpu: avg(&|m| m.cpu.usage),
        gpu: avg(&|m| gmax(m, |g| g.usage)),
        ram: avg(&|m| (m.ram_total > 0).then(|| m.ram_used as f64 * 100.0 / m.ram_total as f64)),
        cpu_temp: avg(&|m| m.cpu.temp),
        gpu_temp: avg(&|m| gmax(m, |g| g.temp)),
        ping: avg(&|m| m.net.ping),
        jitter: avg(&|m| m.net.jitter),
        loss: avg(&|m| m.net.loss),
        fps: avg(&|m| m.fps.as_ref().map(|f| f.fps)),
        hz: avg(&|m| m.hz),
    }
}

fn compare(a: &Benchmark, b: &Benchmark) -> Vec<stats::Comparison> {
    let mut v = vec![
        stats::compare("FPS medios", "fps", &a.fps, &b.fps, false),
        stats::compare("1 % low", "fps", &a.low1, &b.low1, false),
        stats::compare("Ping", "ms", &a.ping, &b.ping, true),
        stats::compare("Uso de CPU", "%", &a.cpu, &b.cpu, true),
        stats::compare("RAM en uso", "MB", &a.ram_mb, &b.ram_mb, true),
        stats::compare("Temperatura de CPU", "°C", &a.cpu_temp, &b.cpu_temp, true),
        stats::compare("Temperatura de GPU", "°C", &a.gpu_temp, &b.gpu_temp, true),
    ];
    v.retain(|c| c.before.is_some() || c.after.is_some());
    // Jugando, usar más CPU puede ser consecuencia de dar más FPS: es un dato, no un veredicto.
    if a.game.is_some() || b.game.is_some() {
        v.iter_mut().filter(|c| c.metric == "Uso de CPU").for_each(|c| c.verdict = "info".into());
    }
    v
}

#[cfg(test)]
mod tests {
    use super::*;
    fn core() -> Arc<Core> {
        Core::new(None, Box::new(|_, _| {})).unwrap()
    }
    #[test]
    fn valida_ajustes() {
        let c = core();
        let set = |f: fn(&mut Settings)| {
            let mut s = Settings::default();
            f(&mut s);
            c.dispatch("setSettings", json!({ "settings": s }))
        };
        assert!(set(|s| s.cpu_limit = 80.0).is_ok());
        assert_eq!(c.settings().cpu_limit, 80.0);
        assert!(set(|s| s.cpu_limit = 130.0).is_err());
        assert!(set(|s| s.cpu_limit = f64::NAN).is_err());
        assert!(set(|s| s.ping_target = "example.com".into()).is_err());
        assert!(set(|s| s.auto_profile = "turbo".into()).is_err());
        assert_eq!(c.settings().cpu_limit, 80.0);
    }
    #[test]
    fn rechaza_llamadas_malformadas() {
        let c = core();
        for (m, a) in [
            ("nada", json!({})),
            ("apply", json!({})),
            ("apply", json!({ "ids": ["inventada"] })),
            ("closeProcess", json!({ "pid": 4294967295u32, "name": "x", "force": true })),
            ("openLink", json!({ "id": "https://evil.example" })),
            ("setQos", json!({ "exe": "..\\x.exe", "on": true })),
            ("addGame", json!({ "path": "C:\\no\\existe.exe" })),
            ("confirmDisplay", json!({ "keep": true })),
        ] {
            assert!(c.dispatch(m, a).is_err(), "{m}");
        }
    }
    #[test]
    fn mide_con_datos_reales_y_guarda_historial() {
        let c = core();
        c.spawn();
        let b = c.capture("t", 10).unwrap();
        assert!(b.cpu.len() >= 5 && b.ram_mb.iter().all(|m| *m > 0.0), "{b:?}");
        assert!(b.fps.is_empty(), "sin juego no hay FPS");
        std::thread::sleep(Duration::from_secs(2));
        assert!(!c.db.history(5).unwrap().is_empty());
        c.shutdown();
    }
}
