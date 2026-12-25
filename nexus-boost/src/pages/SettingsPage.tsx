import { RotateCcw } from "lucide-react";
import { useState } from "react";
import { api, restartAsAdmin, type JournalEntry } from "../api";
import { dateTime } from "../format";
import { useLoad, useStore } from "../store";
import { Page, Panel, ToolRow } from "../ui";
import { useRestore } from "./Dashboard";

const show = (v: { k: string; v?: unknown }) => {
  if (v.k === "absent") return "sin definir";
  if (v.k === "mode") { const m = v.v as { w: number; h: number; hz: number }; return `${m.w}×${m.h} ${m.hz} Hz`; }
  if (v.k === "bin") return (v.v as number[])[0]! & 1 ? "desactivado" : "activado";
  return v.v === "" ? "automático" : String(v.v);
};
const STATE: Record<string, string> = { applied: "Vigente", pending: "Pendiente", reverted: "Restaurado", failed: "No aplicado" };
const what = (e: JournalEntry) => String(e.target.name ?? e.target.key ?? e.target.device ?? (e.target.t === "dns" ? (e.target.ipv6 ? "DNS IPv6" : "DNS IPv4") : { powerScheme: "Plan de energía", powerMode: "Modo de energía", powerSetting: "Ajuste del plan" }[String(e.target.t)] ?? ""));

export function SettingsPage() {
  const { settings, setSettings, run, hw } = useStore();
  const [s, setS] = useState(settings);
  const [journal, reload] = useLoad(() => api("journal"));
  const restore = useRestore(reload);
  const dirty = JSON.stringify({ ...s, autoProfile: 0, keepApps: 0 }) !== JSON.stringify({ ...settings, autoProfile: 0, keepApps: 0 });
  const n = (k: "cpuLimit" | "gpuLimit" | "historyDays", label: string, unit: string, min: number, max: number) => (
    <label className="field"><span>{label}<small>Entre {min} y {max} {unit}</small></span><input type="number" min={min} max={max} value={s[k]} onChange={(e) => setS({ ...s, [k]: +e.target.value })} /></label>
  );
  const sw = (k: "alerts" | "pingEnabled", label: string, note: string) => (
    <label className="field"><span>{label}<small>{note}</small></span><input type="checkbox" role="switch" checked={s[k]} onChange={(e) => setS({ ...s, [k]: e.target.checked })} /></label>
  );
  return (
    <Page title="Configuración" intro="Límites, privacidad y copias de seguridad.">
      <Panel title="Seguridad y monitorización">
        <form className="fields" onSubmit={(e) => { e.preventDefault(); void run(setSettings({ ...s, autoProfile: settings.autoProfile, keepApps: settings.keepApps }), "Configuración guardada"); }}>
          {n("cpuLimit", "Límite de temperatura de CPU", "°C", 60, 100)}
          {n("gpuLimit", "Límite de temperatura de GPU", "°C", 60, 95)}
          {sw("alerts", "Alertas", "Temperatura elevada y uso anormal")}
          <label className="field"><span>Intervalo de lectura<small>Más corto consume algo más de CPU</small></span>
            <select value={s.intervalMs} onChange={(e) => setS({ ...s, intervalMs: +e.target.value })}>{[500, 1000, 2000, 5000].map((v) => <option key={v} value={v}>{v / 1000} s</option>)}</select></label>
          {n("historyDays", "Conservar el historial", "días", 1, 90)}
          {sw("pingEnabled", "Sonda de latencia", "Un ping de 32 bytes cada 2 segundos")}
          <label className="field"><span>Destino del ping<small>Dirección IPv4; por ejemplo, la de tu servidor de juego</small></span><input type="text" value={s.pingTarget} onChange={(e) => setS({ ...s, pingTarget: e.target.value })} /></label>
          <div className="row"><button className="primary" disabled={!dirty}>Guardar</button></div>
        </form>
      </Panel>
      <Panel title="Copia de seguridad y restauración" note="Cada cambio guarda su valor original antes de aplicarse." actions={<>
        <button onClick={() => run(api("exportBackup"), (p) => `Copia guardada en ${p}`)}>Exportar copia</button>
        <button className="danger" onClick={restore}><RotateCcw size={14} /> RESTORE DEFAULTS</button></>}>
        {journal?.length === 0 ? <p className="empty">NEXUS BOOST no ha cambiado nada en este equipo.</p> : (
          <div className="table-wrap scroll"><table><thead><tr><th>Cambio</th><th>Ajuste</th><th>Original</th><th>Aplicado</th><th>Fecha</th><th>Estado</th></tr></thead>
            <tbody>{journal?.map((e) => <tr key={e.id}><td>{e.label}{e.session && <span className="muted"> · perfil</span>}</td><td className="muted">{what(e)}</td><td>{show(e.original)}</td><td>{show(e.applied)}</td><td className="muted">{dateTime(e.ts)}</td><td>{STATE[e.status]}</td></tr>)}</tbody></table></div>
        )}
      </Panel>
      <Panel title="Permisos" note="NEXUS BOOST funciona sin privilegios y pide permiso solo para cada cambio que lo necesita.">
        {hw.elevated ? <p>Ejecutándose como administrador.</p> : <div className="row"><p>Ejecutándose sin privilegios. La lectura de FPS necesita permisos de administrador.</p>{hw.canOptimize && <button onClick={() => run(restartAsAdmin())}>Reiniciar como administrador</button>}</div>}
      </Panel>
      {hw.canOptimize && <Panel title="Herramientas oficiales" note="Programas externos opcionales. NEXUS BOOST no los instala ni los controla.">{["nvidia", "adrenalin", "intelgfx", "ryzenmaster", "xtu", "afterburner", "lhm"].map((t) => <ToolRow key={t} id={t} />)}</Panel>}
      <Panel title="Privacidad"><p>Tus datos se guardan solo en este equipo. Las únicas conexiones son la sonda de latencia, la comparación de DNS y la prueba de velocidad de Cloudflare cuando tú la inicias.</p></Panel>
    </Page>
  );
}
