import { Trash2 } from "lucide-react";
import { useEffect, useState } from "react";
import { api, restartAsAdmin, type Comparison, type HistoryPoint } from "../api";
import { Chart, type Series } from "../Chart";
import { dateTime, num, time } from "../format";
import { useLoad, useStore } from "../store";
import { Button, ComparisonTable, Page, Panel } from "../ui";

const RANGES: [number, string][] = [[0, "En directo"], [60, "1 h"], [360, "6 h"], [1440, "24 h"], [10080, "7 días"]];
const max = (v: (number | null)[]) => { const n = v.filter((x): x is number => x != null); return n.length ? Math.max(...n) : null; };

export function MonitorPage() {
  const { live, settings } = useStore();
  const [range, setRange] = useState(0);
  const [hist, setHist] = useState<HistoryPoint[]>([]);
  useEffect(() => {
    if (!range) return;
    let on = true;
    const load = () => api("history", { minutes: range }).then((h) => on && setHist(h), () => {});
    void load();
    const t = setInterval(load, 10_000);
    return () => { on = false; clearInterval(t); };
  }, [range]);
  const pts: HistoryPoint[] = range ? hist : live.map((m) => ({
    ts: m.ts, cpu: m.cpu.usage, gpu: max(m.gpus.map((g) => g.usage)), ram: (m.ramUsed / m.ramTotal) * 100, cpuTemp: m.cpu.temp, gpuTemp: max(m.gpus.map((g) => g.temp)),
    ping: m.net.ping, jitter: m.net.jitter, loss: m.net.loss, fps: m.fps?.fps ?? null, hz: m.hz,
  }));
  const ts = pts.map((p) => p.ts);
  const s = (k: keyof HistoryPoint, name: string, color = "var(--s1)"): Series => ({ name, color, values: pts.map((p) => p[k]) });
  return (
    <Page title="Monitorización" intro="Datos leídos de los sensores y contadores de tu equipo." actions={<div className="seg">{RANGES.map(([m, l]) => <button key={m} className={range === m ? "on" : ""} aria-pressed={range === m} onClick={() => setRange(m)}>{l}</button>)}</div>}>
      <div className="grid3">
        <Panel><Chart title="CPU" unit="%" max={100} ts={ts} series={[s("cpu", "CPU")]} /></Panel>
        <Panel><Chart title="GPU" unit="%" max={100} ts={ts} series={[s("gpu", "GPU")]} /></Panel>
        <Panel><Chart title="RAM" unit="%" max={100} ts={ts} series={[s("ram", "RAM")]} /></Panel>
        <Panel><Chart title="Temperatura" unit="°C" max={110} limit={Math.min(settings.cpuLimit, settings.gpuLimit)} ts={ts} series={[s("cpuTemp", "CPU"), s("gpuTemp", "GPU", "var(--s2)")]} empty="Ningún sensor de temperatura accesible" /></Panel>
        <Panel><Chart title="FPS" unit="fps" ts={ts} series={[s("fps", "FPS")]} empty="Aparece al jugar, con NEXUS BOOST como administrador" /></Panel>
        <Panel><Chart title="Frecuencia del monitor" unit="Hz" ts={ts} series={[s("hz", "Hz")]} empty="Monitor no detectado" /></Panel>
        <Panel><Chart title="Ping" unit="ms" digits={1} ts={ts} series={[s("ping", "Ping")]} /></Panel>
        <Panel><Chart title="Jitter" unit="ms" digits={1} ts={ts} series={[s("jitter", "Jitter")]} /></Panel>
        <Panel><Chart title="Pérdida de paquetes" unit="%" digits={1} max={Math.max(10, max(pts.map((p) => p.loss)) ?? 0)} ts={ts} series={[s("loss", "Pérdida")]} /></Panel>
      </div>
      <FpsSource />
      <Compare />
      <Events />
    </Page>
  );
}

function FpsSource() {
  const { run, hw, game } = useStore();
  const [f] = useLoad(() => api("fpsStatus"));
  if (!f) return null;
  return (
    <Panel title="Lectura de FPS" note="Usa los eventos de presentación de DXGI y Direct3D 9 que publica Windows (ETW), sin inyectar nada en el juego. Cubre DirectX 9 a 12. No mide los juegos Vulkan u OpenGL que no presentan a través de DXGI.">
      {!hw.canOptimize ? <p className="muted">No disponible en este sistema operativo.</p> : f.error ? <p className="error">{f.error}</p>
        : f.elevated ? <p>{game ? "Midiendo el juego en ejecución." : "Lista: empezará al detectar un juego."}</p>
        : <div className="row"><p>Windows exige permisos de administrador para leer estos eventos.</p><button onClick={() => run(restartAsAdmin())}>Reiniciar como administrador</button></div>}
    </Panel>
  );
}

function Compare() {
  const { run, game } = useStore();
  const [list, reload] = useLoad(() => api("benchmarks"));
  const [label, setLabel] = useState("");
  const [secs, setSecs] = useState(60);
  const [busy, setBusy] = useState(false);
  const [a, setA] = useState<number | null>(null);
  const [b, setB] = useState<number | null>(null);
  const [rows, setRows] = useState<Comparison[] | null>(null);
  const capture = async () => {
    setBusy(true);
    const r = await run(api("capture", { label: label.trim() || `Medición ${time(Date.now() / 1000)}`, seconds: secs }), "Medición guardada");
    if (r) { if (a == null) setA(r.id); else setB(r.id); setLabel(""); await reload(); }
    setBusy(false);
  };
  useEffect(() => {
    setRows(null);
    if (a != null && b != null && a !== b) void run(api("compare", { before: a, after: b })).then(setRows);
  }, [a, b, run]);
  return (
    <Panel title="Comparación antes y después" note="Mide la misma escena del juego antes y después de aplicar ajustes. Solo se marca como mejora un cambio mayor que el ruido de la medida.">
      <form className="row" onSubmit={(e) => { e.preventDefault(); void capture(); }}>
        <input type="text" value={label} onChange={(e) => setLabel(e.target.value)} placeholder={game ? `${game.game.name}, antes` : "Nombre de la medición"} aria-label="Nombre de la medición" maxLength={80} />
        <select value={secs} onChange={(e) => setSecs(+e.target.value)} aria-label="Duración"><option value={30}>30 s</option><option value={60}>60 s</option><option value={120}>120 s</option></select>
        <Button className="primary" busy={busy}>{busy ? "Midiendo" : "Medir"}</Button>
      </form>
      {list?.length === 0 && <p className="empty">Todavía no hay mediciones.</p>}
      {!!list?.length && <div className="table-wrap scroll"><table><thead><tr><th>Medición</th><th>Fecha</th><th className="r">FPS</th><th>Antes</th><th>Después</th><th /></tr></thead>
        <tbody>{list.map((x) => (
          <tr key={x.id}><td>{x.label}{x.game ? ` · ${x.game}` : ""}</td><td className="muted">{dateTime(x.ts)}</td><td className="r">{x.fps.length ? num(x.fps.reduce((s, v) => s + v, 0) / x.fps.length) : "–"}</td>
            <td><input type="radio" name="a" aria-label={`${x.label} como antes`} checked={a === x.id} onChange={() => setA(x.id)} /></td><td><input type="radio" name="b" aria-label={`${x.label} como después`} checked={b === x.id} onChange={() => setB(x.id)} /></td>
            <td className="r"><button className="icon" aria-label={`Borrar ${x.label}`} onClick={async () => { await run(api("deleteBenchmark", { id: x.id })); if (a === x.id) setA(null); if (b === x.id) setB(null); await reload(); }}><Trash2 size={15} /></button></td></tr>
        ))}</tbody></table></div>}
      {rows && <ComparisonTable rows={rows} />}
    </Panel>
  );
}

function Events() {
  const [ev] = useLoad(() => api("events"));
  return (
    <Panel title="Registro" note="Alertas, cambios aplicados y restauraciones.">
      {ev?.length === 0 && <p className="empty">Sin actividad registrada.</p>}
      <ul className="log">{ev?.slice(0, 60).map((e) => <li key={e.id} className={e.level}><time>{dateTime(e.ts)}</time><span>{e.message}</span></li>)}</ul>
    </Panel>
  );
}
