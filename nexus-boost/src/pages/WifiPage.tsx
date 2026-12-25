import { listen } from "@tauri-apps/api/event";
import { RotateCcw } from "lucide-react";
import { useEffect, useState } from "react";
import { api, type DnsResult, type NetworkTest } from "../api";
import { Chart } from "../Chart";
import { dateTime, ms, num, speed, plural } from "../format";
import { useLoad, useStore } from "../store";
import { Button, Findings, Optimizations, Page, Panel, Specs } from "../ui";

export function WifiPage() {
  const { hw, live, now, run, confirm } = useStore();
  const [net, reloadNet] = useLoad(() => api("network"));
  const [health, reloadHealth] = useLoad(() => api("health"));
  const [tests, reloadTests] = useLoad(() => api("networkTests"));
  const [step, setStep] = useState<string | null>(null);
  const [key, setKey] = useState(0);
  useEffect(() => {
    const u = listen<{ step: string }>("nettest", (e) => setStep(e.payload.step));
    return () => void u.then((f) => f());
  }, []);
  const test = async () => {
    if (!(await confirm({ title: "¿Iniciar la prueba de red?", body: <p>Dura unos 30 segundos y usa los servidores públicos de Cloudflare. La prueba de velocidad consume datos: hasta varios cientos de MB en conexiones rápidas.</p>, action: "Iniciar prueba" }))) return;
    setStep("Preparando");
    await run(api("networkTest", { speed: true }));
    setStep(null);
    await Promise.all([reloadTests(), reloadHealth()]);
  };
  const restore = async () => {
    if (!(await confirm({ title: "¿Restaurar los ajustes de red?", body: <p>Vuelven a su valor original el DNS, la energía del adaptador WiFi, los parámetros del adaptador y las prioridades de tráfico.</p>, action: "Restaurar red" }))) return;
    await run(api("restoreNetwork"), (r) => (r.restored ? plural(r.restored, "valor de red restaurado", "valores de red restaurados") : "No había cambios de red que restaurar"));
    await reloadNet();
    setKey((k) => k + 1);
  };
  const w = net?.wifi;
  const n = now?.net;
  const ts = live.map((m) => m.ts);
  return (
    <Page title="WiFi Boost" intro="Latencia, estabilidad y configuración de tu conexión." actions={<>
      <button onClick={restore} disabled={step != null}><RotateCcw size={14} /> RESTORE NETWORK SETTINGS</button>
      <Button className="primary" busy={step != null} onClick={test}>{step ?? "NETWORK TEST"}</Button></>}>
      <div className="cols">
        <Panel><Chart title="Ping" unit="ms" digits={1} ts={ts} series={[{ name: "Ping", color: "var(--s1)", values: live.map((m) => m.net.ping) }]} empty="Sin respuesta del destino" /></Panel>
        <Panel><Chart title="Jitter" unit="ms" digits={1} ts={ts} series={[{ name: "Jitter", color: "var(--s1)", values: live.map((m) => m.net.jitter) }]} empty="Reuniendo muestras" /></Panel>
      </div>
      {tests?.[0] && <TestResult t={tests[0]} prev={tests[1]} />}
      <Panel title="Conexión">
        {net && <Specs items={[
          ["Tipo", net.connected ? { wifi: "WiFi", ethernet: "Ethernet" }[net.kind] ?? "Otro" : "Sin conexión"],
          ["Adaptador", net.adapter], ["Fabricante del controlador", net.manufacturer],
          ["Controlador", net.driverVersion && `${net.driverVersion}${net.driverDate ? ` · ${net.driverDate}` : ""}`],
          ["Velocidad de enlace", speed(net.linkMbps)],
          ...(w ? [["Red", w.ssid], ["Estándar", w.standard], ["Banda y canal", w.band || w.channel ? [w.band, w.channel && `canal ${w.channel}`].filter(Boolean).join(" · ") : null], ["Señal", w.signalPct ? `${w.signalPct} %${w.rssi != null ? ` (${w.rssi} dBm)` : ""}` : null], ["Redes que solapan", w.overlapping]] as [string, string | number | null][] : []),
          ["Dirección IP", net.ipv4], ["Puerta de enlace", net.gateway],
          ["DNS", net.dns.length ? `${net.dns.join(", ")}${net.dnsIsManual ? " (manual)" : ""}` : null],
          ["Pérdida de paquetes", n?.loss != null ? `${num(n.loss, 1)} % (sonda ${n.method} a ${n.target})` : null],
        ]} />}
        {w?.note && <p className="muted">{w.note}</p>}
      </Panel>
      {health && <Panel title="Diagnóstico"><Findings items={health.filter((f) => f.module === "wifi")} /></Panel>}
      <Dns canChange={hw.canOptimize} onChange={reloadNet} />
      <Optimizations key={key} module="wifi" />
    </Page>
  );
}

function TestResult({ t, prev }: { t: NetworkTest; prev?: NetworkTest }) {
  const was = (v: number | null | undefined, f: (n: number | null) => string | null) => (prev && v != null ? `Anterior: ${f(v)}` : "");
  const i = t.internet;
  return (
    <Panel title="Última prueba de red" note={`${dateTime(t.ts)} · sonda ${i.method} a ${i.target}`}>
      <div className="figures">
        <Figure label="Ping" v={ms(i.ping)} u="ms" sub={was(prev?.internet.ping, (x) => `${ms(x)} ms`)} />
        <Figure label="Jitter" v={ms(i.jitter)} u="ms" sub={was(prev?.internet.jitter, (x) => `${ms(x)} ms`)} />
        <Figure label="Pérdida" v={num(i.loss, 1)} u="%" sub={was(prev?.internet.loss, (x) => `${num(x, 1)} %`)} />
        <Figure label="Descarga" v={num(t.downMbps)} u="Mbps" sub={was(prev?.downMbps, (x) => `${num(x)} Mbps`)} />
        <Figure label="Subida" v={num(t.upMbps)} u="Mbps" sub={was(prev?.upMbps, (x) => `${num(x)} Mbps`)} />
        <Figure label="Ping con carga" v={ms(t.loadedPing)} u="ms" sub={t.gateway ? `Router: ${ms(t.gateway.ping)} ms` : ""} />
      </div>
      <ul className="plain">{t.advice.map((a) => <li key={a}>{a}</li>)}</ul>
      {t.errors.map((e) => <p key={e} className="error">{e}</p>)}
    </Panel>
  );
}
const Figure = ({ label, v, u, sub }: { label: string; v: string | null; u: string; sub: string }) => <div><span>{label}</span><strong>{v ?? "–"}<small>{v && u}</small></strong><em>{sub}</em></div>;

function Dns({ canChange, onChange }: { canChange: boolean; onChange: () => void }) {
  const { run, confirm } = useStore();
  const [rows, setRows] = useState<DnsResult[] | null>(null);
  const [busy, setBusy] = useState(false);
  const [custom, setCustom] = useState("");
  const bench = async () => { setBusy(true); setRows(await run(api("dnsBenchmark"))); setBusy(false); };
  const set = async (id: string, name: string, c?: string) => {
    if (!(await confirm({ title: `¿Usar ${name}?`, body: <><p>El DNS traduce nombres de servidores. Uno más rápido acelera la primera conexión, pero no baja el ping dentro de la partida.</p><p>Se guarda tu configuración actual y Windows pedirá permiso de administrador.</p></>, action: "Cambiar DNS" }))) return;
    setBusy(true);
    await run(api("setDns", { id, custom: c }), "DNS cambiado");
    onChange();
    setRows(await run(api("dnsBenchmark")));
    setBusy(false);
  };
  const best = rows?.filter((r) => r.ms != null && r.ok === r.total).sort((a, b) => a.ms! - b.ms!)[0];
  return (
    <Panel title="DNS" note="Mide el tiempo de respuesta real de cada servidor desde tu conexión." actions={<Button busy={busy} onClick={bench}>Comparar servidores</Button>}>
      {rows && <div className="table-wrap"><table><thead><tr><th>Servidor</th><th>Direcciones</th><th className="r">Respuesta</th><th className="r">Correctas</th><th /></tr></thead>
        <tbody>{rows.map((r) => (
          <tr key={r.id}><td>{r.name}{r === best && <span className="verdict improved"> El más rápido</span>}</td><td className="muted">{r.servers.replace(",", ", ")}</td><td className="r">{r.ms == null ? "Sin respuesta" : `${ms(r.ms)} ms`}</td><td className="r">{r.ok}/{r.total}</td>
            <td className="r">{r.current ? <span className="muted">En uso</span> : canChange && r.ok > 0 && <button disabled={busy} onClick={() => set(r.id, r.name)}>Usar</button>}</td></tr>
        ))}</tbody></table></div>}
      {canChange && <form className="row" onSubmit={(e) => { e.preventDefault(); void set("custom", "este DNS", custom); }}>
        <input type="text" value={custom} onChange={(e) => setCustom(e.target.value)} placeholder="9.9.9.9, 149.112.112.112" aria-label="DNS personalizado (IPv4)" />
        <button disabled={busy || !custom.trim()}>Usar personalizado</button>
        <button type="button" disabled={busy} onClick={() => set("auto", "el DNS automático del router")}>Volver a automático</button>
      </form>}
    </Panel>
  );
}
