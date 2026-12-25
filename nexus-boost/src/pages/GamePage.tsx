import { Trash2 } from "lucide-react";
import { useState } from "react";
import { api } from "../api";
import { num, plural } from "../format";
import { useLoad, useStore } from "../store";
import { Button, Page, Panel } from "../ui";

export const PROFILE: Record<string, string> = { balanced: "BALANCED", gaming: "GAMING", max: "MAX PERFORMANCE" };
const PROFILES: [string, string, string[]][] = [
  ["balanced", "Lo mínimo para jugar sin cambiar el comportamiento del equipo.", ["Modo Juego de Windows"]],
  ["gaming", "Prioriza el juego y mantiene temperaturas razonables.", ["Todo lo de BALANCED", "Modo de energía de máximo rendimiento", "WiFi sin ahorro de energía", "Sin grabación en segundo plano", "Aplicaciones en segundo plano en modo eficiencia"]],
  ["max", "Todo el rendimiento disponible, con más consumo y ruido.", ["Todo lo de GAMING", "Plan de alto rendimiento si es compatible", "PCI Express y USB sin ahorro de energía"]],
];

export function GamePage() {
  const { session, game, hw, settings, setSettings, run, now } = useStore();
  const [busy, setBusy] = useState<string | null>(null);
  const toggle = async (p: string) => {
    setBusy(p);
    if (session?.profile === p) await run(api("stopProfile"), "Perfil desactivado y ajustes restaurados");
    else await run(api("startProfile", { profile: p }), `Perfil ${PROFILE[p]} activado`);
    setBusy(null);
  };
  return (
    <Page title="Game Mode" intro="Perfiles temporales: se aplican al jugar y se restauran al cerrar el juego.">
      <Panel>
        <p className="game-now">{game ? <><i className="live" /><b>{game.game.name}</b> en ejecución{now?.fps ? ` · ${num(now.fps.fps)} FPS` : ""}</> : "Ningún juego en ejecución"}</p>
        {session && <p className="muted">{PROFILE[session.profile]} activo{session.game ? ` hasta que cierres ${session.game}` : ". Se ligará al primer juego que abras"}. {session.eco.length > 0 && `${plural(session.eco.length, "proceso", "procesos")} en modo eficiencia.`}</p>}
        {session?.notes.map((n) => <p key={n} className="muted">{n}</p>)}
      </Panel>
      <div className="profiles">{PROFILES.map(([id, text, items]) => (
        <section key={id} className={`panel ${session?.profile === id ? "on" : ""}`}>
          <h2>{PROFILE[id]}</h2><p>{text}</p>
          <ul className="plain">{items.map((i) => <li key={i}>{i}</li>)}</ul>
          <Button className={session?.profile === id ? "" : "primary"} busy={busy === id} disabled={busy != null || !hw.canOptimize} onClick={() => toggle(id)}>{session?.profile === id ? "Desactivar y restaurar" : "Activar"}</Button>
        </section>
      ))}</div>
      {!hw.canOptimize && <p className="muted">Los perfiles solo están disponibles en Windows.</p>}
      <Panel title="Activación automática" note="Al detectar un juego se aplica el perfil elegido. No requiere permisos de administrador.">
        <div className="seg">{["off", "balanced", "gaming", "max"].map((p) => <button key={p} className={settings.autoProfile === p ? "on" : ""} aria-pressed={settings.autoProfile === p} onClick={() => run(setSettings({ ...settings, autoProfile: p }))}>{p === "off" ? "Desactivada" : PROFILE[p]}</button>)}</div>
      </Panel>
      <Games />
      <Keep />
    </Page>
  );
}

function Games() {
  const { run, game, hw, confirm } = useStore();
  const [games, reload] = useLoad(() => api("games", { refresh: false }));
  const [qos, reloadQos] = useLoad(() => api("qos"));
  const [path, setPath] = useState("");
  const add = async () => { if (await run(api("addGame", { path }), "Juego añadido")) { setPath(""); await reload(); } };
  const on = game && qos?.includes(game.exe.toLowerCase());
  const prio = async () => {
    if (!on && !(await confirm({ title: `¿Priorizar el tráfico de ${game!.exe}?`, body: <><p>Crea una directiva de QoS de Windows que marca sus paquetes UDP con DSCP 46.</p><p>Solo ayuda si tu router respeta esa marca (WMM o QoS por DSCP). Se activa tras reiniciar Windows y pide permiso de administrador.</p></>, action: "Crear directiva" }))) return;
    await run(api("setQos", { exe: game!.exe, on: !on }), on ? "Prioridad eliminada" : "Prioridad creada. Reinicia Windows para activarla");
    await reloadQos();
  };
  return (
    <Panel title="Juegos detectados" note="Steam, Epic Games, GOG y Riot. Puedes añadir otros por la ruta de su .exe." actions={<button onClick={() => run(api("games", { refresh: true }).then(reload))}>Buscar de nuevo</button>}>
      {game && hw.canOptimize && <div className="tool"><div><strong>Prioridad de red para {game.exe}</strong><p>Marca su tráfico para routers compatibles con QoS.</p></div><button onClick={prio}>{on ? "Quitar prioridad" : "Priorizar"}</button></div>}
      {games?.length === 0 && <p className="empty">No se han encontrado juegos instalados.</p>}
      <ul className="list">{games?.map((g) => (
        <li key={g.id}><div><strong>{g.name}</strong><p title={g.path}>{g.source} · {g.path}</p></div>
          {g.source === "Manual" && <button className="icon" aria-label={`Quitar ${g.name}`} onClick={() => run(api("removeGame", { id: g.id }).then(reload))}><Trash2 size={15} /></button>}</li>
      ))}</ul>
      {hw.canOptimize && <form className="row" onSubmit={(e) => { e.preventDefault(); void add(); }}>
        <input type="text" value={path} onChange={(e) => setPath(e.target.value)} placeholder="C:\Juegos\MiJuego\juego.exe" aria-label="Ruta del ejecutable" /><button disabled={!path.trim()}>Añadir juego</button></form>}
    </Panel>
  );
}

function Keep() {
  const { settings, setSettings, run } = useStore();
  const [name, setName] = useState("");
  const save = (keepApps: string[], ok: string) => run(setSettings({ ...settings, keepApps }), ok);
  return (
    <Panel title="Aplicaciones que no se tocan" note="Los perfiles nunca cierran nada. Ponen el resto de aplicaciones en modo eficiencia; las de esta lista siguen a pleno rendimiento.">
      <div className="chips">{settings.keepApps.map((a) => <span key={a}>{a}<button aria-label={`Quitar ${a}`} onClick={() => save(settings.keepApps.filter((x) => x !== a), "Lista actualizada")}>×</button></span>)}</div>
      <form className="row" onSubmit={(e) => { e.preventDefault(); const n = name.trim().toLowerCase(); if (n && !settings.keepApps.includes(n)) void save([...settings.keepApps, n], "Lista actualizada"); setName(""); }}>
        <input type="text" value={name} onChange={(e) => setName(e.target.value)} placeholder="aplicacion.exe" aria-label="Nombre del ejecutable" /><button disabled={!name.trim()}>Añadir</button></form>
    </Panel>
  );
}
