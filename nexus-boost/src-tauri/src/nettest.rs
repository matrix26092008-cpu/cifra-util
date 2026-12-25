//! Pruebas de red reales: latencia, DNS y velocidad.
use crate::model::R;
use crate::platform::Platform;
use crate::stats;
use serde::Serialize;
use std::collections::VecDeque;
use std::io::Read;
use std::net::{IpAddr, Ipv4Addr, SocketAddr, TcpStream, UdpSocket};
use std::sync::atomic::{AtomicBool, AtomicU64, Ordering};
use std::sync::{Arc, Mutex};
use std::time::{Duration, Instant};

const TIMEOUT: Duration = Duration::from_millis(1000);

fn tcp_ping(ip: Ipv4Addr) -> Option<f64> {
    let t = Instant::now();
    TcpStream::connect_timeout(&SocketAddr::new(IpAddr::V4(ip), 443), TIMEOUT).ok()?;
    Some(t.elapsed().as_secs_f64() * 1000.0)
}

/// Sonda de latencia. Usa ICMP y pasa a TCP 443 solo si la red bloquea ICMP.
#[derive(Default)]
pub struct Pinger {
    use_tcp: bool,
    ok_once: bool,
    fails: u32,
}

impl Pinger {
    pub fn method(&self) -> &'static str {
        if self.use_tcp { "TCP" } else { "ICMP" }
    }
    pub fn ping(&mut self, p: &dyn Platform, ip: Ipv4Addr) -> Option<f64> {
        if self.use_tcp {
            return tcp_ping(ip);
        }
        let r = p.icmp(ip, TIMEOUT);
        if r.is_some() {
            self.ok_once = true;
            self.fails = 0;
        } else {
            self.fails += 1;
            if !self.ok_once && self.fails >= 3 && tcp_ping(ip).is_some() {
                self.use_tcp = true;
            }
        }
        r
    }
}

/// Ventana deslizante de sondas para ping, jitter y pérdida.
#[derive(Default)]
pub struct Window(pub VecDeque<Option<f64>>);

impl Window {
    pub fn push(&mut self, v: Option<f64>) {
        self.0.push_back(v);
        while self.0.len() > 30 {
            self.0.pop_front();
        }
    }
    pub fn rtts(&self) -> Vec<f64> {
        self.0.iter().flatten().copied().collect()
    }
    pub fn loss(&self) -> Option<f64> {
        (self.0.len() >= 5).then(|| self.0.iter().filter(|v| v.is_none()).count() as f64 * 100.0 / self.0.len() as f64)
    }
}

pub fn series(p: &dyn Platform, ip: Ipv4Addr, n: usize, gap_ms: u64) -> (Vec<Option<f64>>, &'static str) {
    let mut pg = Pinger::default();
    let mut v = vec![];
    for _ in 0..3 {
        // Decide el método antes de contar, para que el cambio a TCP no cuente como pérdida.
        if pg.ping(p, ip).is_some() {
            break;
        }
    }
    for _ in 0..n {
        v.push(pg.ping(p, ip));
        std::thread::sleep(Duration::from_millis(gap_ms));
    }
    (v, pg.method())
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Latency {
    pub target: String,
    pub method: String,
    pub samples: Vec<f64>,
    pub ping: Option<f64>,
    pub jitter: Option<f64>,
    pub loss: f64,
}

pub fn latency(p: &dyn Platform, ip: Ipv4Addr, n: usize) -> Latency {
    let (v, method) = series(p, ip, n, 100);
    let ok: Vec<f64> = v.iter().flatten().copied().collect();
    Latency {
        target: ip.to_string(),
        method: method.into(),
        ping: stats::median(&ok),
        jitter: stats::jitter(&ok),
        loss: (v.len() - ok.len()) as f64 * 100.0 / v.len().max(1) as f64,
        samples: ok,
    }
}

// ---------- DNS

pub struct DnsProvider {
    pub id: &'static str,
    pub name: &'static str,
    pub v4: &'static str,
    pub v6: &'static str,
}

pub const DNS_PROVIDERS: [DnsProvider; 4] = [
    DnsProvider { id: "cloudflare", name: "Cloudflare", v4: "1.1.1.1,1.0.0.1", v6: "2606:4700:4700::1111,2606:4700:4700::1001" },
    DnsProvider { id: "google", name: "Google", v4: "8.8.8.8,8.8.4.4", v6: "2001:4860:4860::8888,2001:4860:4860::8844" },
    DnsProvider { id: "quad9", name: "Quad9", v4: "9.9.9.9,149.112.112.112", v6: "2620:fe::fe,2620:fe::9" },
    DnsProvider { id: "opendns", name: "OpenDNS", v4: "208.67.222.222,208.67.220.220", v6: "2620:119:35::35,2620:119:53::53" },
];

pub fn dns_packet(id: u16, host: &str) -> Vec<u8> {
    let mut q = id.to_be_bytes().to_vec();
    q.extend([1, 0, 0, 1, 0, 0, 0, 0, 0, 0]);
    for l in host.split('.') {
        q.push(l.len() as u8);
        q.extend(l.as_bytes());
    }
    q.extend([0, 0, 1, 0, 1]);
    q
}

/// Respuesta válida: mismo id, bit QR y código NOERROR.
pub fn dns_ok(id: u16, r: &[u8]) -> bool {
    r.len() >= 12 && r[..2] == id.to_be_bytes() && r[2] & 0x80 != 0 && r[3] & 0x0F == 0
}

fn dns_query(server: IpAddr, host: &str, id: u16) -> Option<f64> {
    let s = UdpSocket::bind(if server.is_ipv4() { "0.0.0.0:0" } else { "[::]:0" }).ok()?;
    s.connect((server, 53)).ok()?;
    s.set_read_timeout(Some(TIMEOUT)).ok()?;
    let t = Instant::now();
    s.send(&dns_packet(id, host)).ok()?;
    let mut b = [0; 1500];
    let n = s.recv(&mut b).ok()?;
    dns_ok(id, &b[..n]).then(|| t.elapsed().as_secs_f64() * 1000.0)
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct DnsResult {
    pub id: String,
    pub name: String,
    pub servers: String,
    pub ms: Option<f64>,
    pub ok: usize,
    pub total: usize,
    pub current: bool,
}

const HOSTS: [&str; 6] = ["www.google.com", "steampowered.com", "epicgames.com", "www.twitch.tv", "riotgames.com", "www.ea.com"];

pub fn dns_benchmark(current: &[String]) -> Vec<DnsResult> {
    let mut todo: Vec<(String, String, String, bool)> = DNS_PROVIDERS
        .iter()
        .map(|d| (d.id.into(), d.name.into(), d.v4.into(), current.iter().any(|c| d.v4.split(',').any(|v| v == c))))
        .collect();
    if let Some(c) = current.iter().find(|c| c.parse::<Ipv4Addr>().is_ok()).filter(|_| !todo.iter().any(|t| t.3)) {
        todo.insert(0, ("current".into(), "DNS actual".into(), c.clone(), true));
    }
    std::thread::scope(|s| {
        let hs: Vec<_> = todo
            .into_iter()
            .map(|(id, name, servers, current)| {
                s.spawn(move || {
                    let ip: Option<IpAddr> = servers.split(',').next().and_then(|s| s.parse().ok());
                    // Dos rondas; se conserva la segunda para medir con la caché del servidor caliente.
                    let ms: Vec<f64> = ip
                        .map(|ip| {
                            HOSTS.iter().enumerate().filter_map(|(i, h)| {
                                dns_query(ip, h, 0x4e00 + i as u16);
                                dns_query(ip, h, 0x4f00 + i as u16)
                            }).collect()
                        })
                        .unwrap_or_default();
                    DnsResult { id, name, servers, ms: stats::median(&ms), ok: ms.len(), total: HOSTS.len(), current }
                })
            })
            .collect();
        hs.into_iter().filter_map(|h| h.join().ok()).collect()
    })
}

// ---------- Velocidad (extremos públicos de speed.cloudflare.com)

fn agent() -> ureq::Agent {
    ureq::Agent::config_builder()
        .timeout_connect(Some(Duration::from_secs(5)))
        .timeout_global(Some(Duration::from_secs(20)))
        .user_agent("nexus-boost")
        .http_status_as_error(false) // para leer Retry-After
        .tls_config(ureq::tls::TlsConfig::builder().provider(ureq::tls::TlsProvider::NativeTls).root_certs(ureq::tls::RootCerts::PlatformVerifier).build())
        .build()
        .into()
}

struct Upload {
    left: usize,
    sent: Arc<AtomicU64>,
    stop: Arc<AtomicBool>,
}
impl Read for Upload {
    fn read(&mut self, b: &mut [u8]) -> std::io::Result<usize> {
        if self.stop.load(Ordering::Relaxed) {
            return Ok(0);
        }
        let n = b.len().min(self.left);
        b[..n].fill(0x55);
        self.left -= n;
        self.sent.fetch_add(n as u64, Ordering::Relaxed);
        Ok(n)
    }
}

/// Mbps medidos con 4 conexiones durante `secs`, descartando el arranque de TCP.
/// Ejecuta `during` a la vez para medir la latencia con la línea cargada.
///
/// El servidor tiene una cuota por IP y hora, así que en líneas muy rápidas puede rechazar una petición
/// a mitad de prueba. Para gastar menos, se para al pasar de `ENOUGH` bytes. La medida se cierra en ese instante (hasta entonces las 4 conexiones iban
/// completas) y solo vale si ya cubre `MIN_WINDOW`.
const DOWN_CHUNK: u64 = 90_000_000;
const MIN_WINDOW: f64 = 2.0;
const ENOUGH: u64 = 300_000_000;
const SPEED_HOST: &str = "https://speed.cloudflare.com";

fn check(r: &ureq::http::Response<ureq::Body>) -> R<()> {
    if r.status().is_success() {
        return Ok(());
    }
    if r.status().as_u16() != 429 {
        return Err(format!("el servidor de prueba respondió {}", r.status().as_u16()));
    }
    let wait = r.headers().get("retry-after").and_then(|v| v.to_str().ok()?.parse::<u64>().ok());
    Err(match wait {
        Some(s) => format!("el servidor de prueba ha limitado las peticiones desde tu red. Podrás repetirla en unos {} min.", s.div_ceil(60).max(1)),
        None => "el servidor de prueba ha limitado las peticiones desde tu red. Repítela más tarde.".into(),
    })
}

fn throughput(host: &str, up: bool, secs: u64, during: impl FnOnce() -> Vec<f64>) -> R<(f64, Vec<f64>)> {
    let bytes = Arc::new(AtomicU64::new(0));
    let stop = Arc::new(AtomicBool::new(false));
    // Primer fallo: cuándo, bytes hasta entonces y motivo.
    let failed: Arc<Mutex<Option<(Instant, u64, String)>>> = Default::default();
    let (mbps, window, lat) = std::thread::scope(|s| {
        let hs: Vec<_> = (0..4)
            .map(|_| {
                let (bytes, stop, failed) = (bytes.clone(), stop.clone(), failed.clone());
                let run = move |bytes: &Arc<AtomicU64>, stop: &Arc<AtomicBool>| -> R<()> {
                    let ag = agent();
                    while !stop.load(Ordering::Relaxed) {
                        if up {
                            let mut body = Upload { left: 25_000_000, sent: bytes.clone(), stop: stop.clone() };
                            let r = ag.post(format!("{host}/__up")).send(ureq::SendBody::from_reader(&mut body)).map_err(|e| e.to_string())?;
                            check(&r)?;
                        } else {
                            let mut r = ag.get(format!("{host}/__down?bytes={DOWN_CHUNK}")).call().map_err(|e| e.to_string())?;
                            check(&r)?;
                            let mut rd = r.body_mut().as_reader();
                            let mut b = [0u8; 65536];
                            while !stop.load(Ordering::Relaxed) {
                                match rd.read(&mut b) {
                                    Ok(0) => break,
                                    Ok(n) => bytes.fetch_add(n as u64, Ordering::Relaxed),
                                    Err(e) => return Err(e.to_string()),
                                };
                            }
                        }
                    }
                    Ok(())
                };
                s.spawn(move || {
                    if let Err(e) = run(&bytes, &stop) {
                        if !stop.load(Ordering::Relaxed) {
                            let mut f = failed.lock().unwrap();
                            if f.is_none() {
                                *f = Some((Instant::now(), bytes.load(Ordering::Relaxed), e));
                            }
                        }
                    }
                })
            })
            .collect();
        std::thread::sleep(Duration::from_millis(1500));
        let (t, b0) = (Instant::now(), bytes.load(Ordering::Relaxed));
        let mut lat = during();
        let lat_end = Instant::now();
        while t.elapsed().as_secs() < secs && failed.lock().unwrap().is_none() {
            if t.elapsed().as_secs_f64() >= MIN_WINDOW && bytes.load(Ordering::Relaxed) >= ENOUGH {
                break;
            }
            std::thread::sleep(Duration::from_millis(50));
        }
        let (end, b1) = failed.lock().unwrap().as_ref().map(|f| (f.0, f.1)).unwrap_or_else(|| (Instant::now(), bytes.load(Ordering::Relaxed)));
        stop.store(true, Ordering::Relaxed);
        for h in hs {
            let _ = h.join();
        }
        if end < lat_end {
            lat.clear(); // parte de las muestras se tomó ya sin carga
        }
        let window = end.saturating_duration_since(t).as_secs_f64();
        (b1.saturating_sub(b0) as f64 * 8.0 / 1e6 / window.max(1e-3), window, lat)
    });
    let err = failed.lock().unwrap().take().map(|f| f.2);
    if let Some(e) = err.filter(|_| window < MIN_WINDOW) {
        return Err(e);
    }
    if mbps < 0.01 {
        return Err("no ha circulado tráfico".into());
    }
    Ok((mbps, lat))
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct NetworkTest {
    pub ts: i64,
    pub internet: Latency,
    pub gateway: Option<Latency>,
    pub down_mbps: Option<f64>,
    pub up_mbps: Option<f64>,
    pub loaded_ping: Option<f64>,
    pub errors: Vec<String>,
    pub advice: Vec<String>,
}

pub fn full(p: &dyn Platform, target: Ipv4Addr, gateway: Option<Ipv4Addr>, speed: bool, step: impl Fn(&str)) -> NetworkTest {
    let mut t = NetworkTest { ts: crate::model::now(), ..Default::default() };
    if let Some(g) = gateway {
        step("Latencia con tu router");
        let (v, m) = series(p, g, 20, 50);
        let ok: Vec<f64> = v.iter().flatten().copied().collect();
        // Muchos routers no responden a ping: sin respuestas no se interpreta como pérdida.
        if !ok.is_empty() {
            t.gateway = Some(Latency {
                target: g.to_string(),
                method: m.into(),
                ping: stats::median(&ok),
                jitter: stats::jitter(&ok),
                loss: (v.len() - ok.len()) as f64 * 100.0 / v.len() as f64,
                samples: ok,
            });
        }
    }
    step("Latencia con Internet");
    t.internet = latency(p, target, 40);
    if speed {
        step("Velocidad de descarga");
        match throughput(SPEED_HOST, false, 7, || series(p, target, 25, 100).0.into_iter().flatten().collect()) {
            Ok((m, l)) => {
                t.down_mbps = Some(m);
                t.loaded_ping = stats::median(&l);
            }
            Err(e) => t.errors.push(format!("Descarga: {e}")),
        }
        step("Velocidad de subida");
        match throughput(SPEED_HOST, true, 6, Vec::new) {
            Ok((m, _)) => t.up_mbps = Some(m),
            Err(e) => t.errors.push(format!("Subida: {e}")),
        }
    }
    t.advice = advice(&t);
    t
}

pub fn advice(t: &NetworkTest) -> Vec<String> {
    let mut a = vec![];
    if let Some(g) = &t.gateway {
        if g.loss > 2.0 || g.jitter.is_some_and(|j| j > 8.0) || g.ping.is_some_and(|p| p > 15.0) {
            a.push("El problema empieza en tu red local: la conexión con el router ya es inestable. Prueba con cable, acércate al router o cambia a 5/6 GHz.".into());
        } else if t.internet.loss > 2.0 {
            a.push("Tu red local va bien, pero se pierden paquetes hacia Internet: apunta al operador o a la línea.".into());
        }
    }
    if let (Some(i), Some(l)) = (t.internet.ping, t.loaded_ping) {
        if l - i > 40.0 {
            a.push(format!("El ping sube {:.0} ms con la línea cargada (bufferbloat). Activa QoS/SQM en el router o evita descargas mientras juegas.", l - i));
        }
    }
    if a.is_empty() && t.internet.ping.is_some() {
        a.push("No se han detectado problemas de estabilidad en esta prueba.".into());
    }
    a
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn paquete_dns() {
        let p = dns_packet(0x1234, "a.bc");
        assert_eq!(p, [0x12, 0x34, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, b'a', 2, b'b', b'c', 0, 0, 1, 0, 1]);
        assert!(!dns_ok(0x1234, &p));
        assert!(dns_ok(0x1234, &[0x12, 0x34, 0x81, 0x80, 0, 1, 0, 1, 0, 0, 0, 0]));
        assert!(!dns_ok(0x1234, &[0x12, 0x34, 0x81, 0x83, 0, 1, 0, 1, 0, 0, 0, 0]));
    }
    #[test]
    fn ventana() {
        let mut w = Window::default();
        assert_eq!(w.loss(), None);
        for i in 0..40 {
            w.push((i % 10 != 0).then_some(5.0));
        }
        assert_eq!(w.0.len(), 30);
        assert_eq!(w.loss(), Some(10.0));
    }
    #[test]
    fn consejos() {
        let l = |ping, loss| Latency { ping: Some(ping), loss, ..Default::default() };
        let t = NetworkTest { internet: l(20.0, 0.0), gateway: Some(l(2.0, 0.0)), loaded_ping: Some(120.0), ..Default::default() };
        assert!(advice(&t)[0].contains("bufferbloat"));
        let t = NetworkTest { internet: l(20.0, 0.0), gateway: Some(l(2.0, 10.0)), ..Default::default() };
        assert!(advice(&t)[0].contains("red local"));
    }

    /// Servidor local que envía 25 Mb/s por conexión y rechaza las peticiones pasado `cut`.
    fn server(cut: Duration) -> String {
        use std::io::{BufRead, BufReader, Write};
        let l = std::net::TcpListener::bind("127.0.0.1:0").unwrap();
        let host = format!("http://{}", l.local_addr().unwrap());
        let start = Instant::now();
        std::thread::spawn(move || {
            for c in l.incoming().flatten() {
                std::thread::spawn(move || -> std::io::Result<()> {
                    let mut rd = BufReader::new(c.try_clone()?);
                    let mut c = c;
                    loop {
                        let mut line = String::new();
                        while line != "\r\n" {
                            line.clear();
                            if rd.read_line(&mut line)? == 0 {
                                return Ok(());
                            }
                        }
                        if start.elapsed() > cut {
                            c.write_all(b"HTTP/1.1 429 Too Many Requests\r\nRetry-After: 3494\r\nContent-Length: 0\r\n\r\n")?;
                            continue;
                        }
                        // 0,5 s por respuesta: 50 bloques de 31 250 bytes, uno cada 10 ms.
                        c.write_all(b"HTTP/1.1 200 OK\r\nContent-Length: 1562500\r\n\r\n")?;
                        let t = Instant::now();
                        for i in 1..=50u64 {
                            c.write_all(&[0u8; 31_250])?;
                            std::thread::sleep(Duration::from_millis(10 * i).saturating_sub(t.elapsed()));
                        }
                    }
                });
            }
        });
        host
    }
    #[test]
    fn descarga_mide_la_velocidad_real() {
        let (m, l) = throughput(&server(Duration::from_secs(60)), false, 4, || vec![1.0]).unwrap();
        assert!((m - 100.0).abs() < 8.0, "{m}");
        assert_eq!(l, [1.0]);
    }
    #[test]
    fn corte_tardio_no_rebaja_la_cifra() {
        let slow = || {
            std::thread::sleep(Duration::from_secs(5));
            vec![1.0]
        };
        let (m, l) = throughput(&server(Duration::from_millis(4200)), false, 6, slow).unwrap();
        assert!((m - 100.0).abs() < 8.0, "{m}");
        assert!(l.is_empty(), "latencia tomada en parte sin carga");
    }
    #[test]
    fn corte_temprano_no_da_cifra() {
        let e = throughput(&server(Duration::from_millis(800)), false, 4, Vec::new).unwrap_err();
        assert!(e.contains("59 min"), "{e}");
    }
}
