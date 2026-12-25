import { useState } from "react";
import { api, type StartupItem } from "../api";
import { Chart } from "../Chart";
import { gb, num } from "../format";
import { Processes } from "../Processes";
import { useLoad, useStore } from "../store";
import { Page, Panel, Specs } from "../ui";

export function RamPage() {
  const { hw, live, now } = useStore();
  const pct = now ? (now.ramUsed / now.ramTotal) * 100 : null;
  return (
    <Page title="RAM Boost" intro="Encuentra qué ocupa tu memoria y decide qué cerrar.">
      <Panel><Chart title="Memoria en uso" unit="%" max={100} ts={live.map((m) => m.ts)} series={[{ name: "RAM", color: "var(--s1)", values: live.map((m) => (m.ramUsed / m.ramTotal) * 100) }]} /></Panel>
      <Panel title="Memoria">
        <Specs items={[
          ["Instalada", `${gb(hw.ram.totalBytes, 0)} GB`],
          ["En uso", now && `${gb(now.ramUsed)} GB (${num(pct)} %)`],
          ["Disponible", now && `${gb(now.ramTotal - now.ramUsed)} GB`],
          ["Ranuras ocupadas", hw.ram.slots ? `${hw.ram.modules.length} de ${hw.ram.slots}` : null],
          ...hw.ram.modules.map((m): [string, string] => [m.slot, `${num(m.sizeMb / 1024)} GB ${m.kind ?? ""}${m.configuredMts ? ` a ${m.configuredMts} MT/s` : ""}${m.manufacturer ? ` · ${m.manufacturer}` : ""}${m.part ? ` ${m.part}` : ""}`]),
        ]} />
        <p className="muted">{pct != null && pct >= 85 ? "Queda poca memoria: cierra primero las aplicaciones de la tabla que no uses al jugar." : "Tienes margen suficiente. Vaciar la memoria caché no mejoraría los FPS: Windows la libera sola cuando un juego la necesita."}</p>
      </Panel>
      <Processes title="Aplicaciones que más memoria usan" sort="mem" />
      <Startup />
    </Page>
  );
}

function Startup() {
  const { run, confirm } = useStore();
  const [items, reload] = useLoad(() => api("startup"));
  const [busy, setBusy] = useState<string | null>(null);
  const toggle = async (i: StartupItem) => {
    if (i.enabled && !(await confirm({ title: `¿Quitar ${i.name} del inicio?`, body: <p>La aplicación seguirá instalada y podrás abrirla a mano. {i.needsAdmin && "Windows te pedirá permiso de administrador."}</p>, action: "Quitar del inicio" }))) return;
    setBusy(i.id);
    await run(api("setStartup", { id: i.id, enabled: !i.enabled }), i.enabled ? "Ya no se abrirá al iniciar" : "Se abrirá al iniciar");
    await reload();
    setBusy(null);
  };
  return (
    <Panel title="Aplicaciones de inicio" note="Se abren solas al encender el equipo y ocupan memoria aunque no las uses.">
      {items?.length === 0 && <p className="empty">No hay aplicaciones de inicio.</p>}
      <ul className="list">{items?.map((i) => (
        <li key={i.id}><div><strong>{i.name}</strong><p title={i.command}>{i.scope} · {i.command}</p></div>
          <input type="checkbox" role="switch" aria-label={`Abrir ${i.name} al iniciar`} checked={i.enabled} disabled={busy != null} onChange={() => toggle(i)} /></li>
      ))}</ul>
    </Panel>
  );
}
