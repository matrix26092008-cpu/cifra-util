import { useEffect, useRef, useState } from "react";
import { listen } from "@tauri-apps/api/event";
import { api, type Display, type Mode } from "../api";
import { num, plural } from "../format";
import { useLoad, useStore } from "../store";
import { Optimizations, Page, Panel, Specs } from "../ui";

const range = (r: [number, number] | null | undefined) => r && `${r[0]}–${r[1]} Hz`;

export function DisplayPage() {
  const { run, hw } = useStore();
  const [d, reload, err] = useLoad(() => api("displays"));
  const [pending, setPending] = useState<{ mode: Mode; seconds: number } | null>(null);
  const change = async (x: Display, mode: Mode) => {
    const r = await run(api("setDisplay", { device: x.device, mode }));
    if (r) setPending({ mode, seconds: r.seconds });
  };
  const finish = async (keep: boolean) => {
    setPending(null);
    await run(api("confirmDisplay", { keep }), keep ? "Modo de pantalla guardado" : "Se ha vuelto al modo anterior");
    await reload();
  };
  return (
    <Page title="Display Boost" intro={d ? plural(d.items.length, "pantalla conectada", "pantallas conectadas") : "Leyendo los monitores"} actions={hw.canOptimize && <button onClick={() => run(api("openLink", { id: "win-display" }))}>Pantalla avanzada de Windows</button>}>
      {err && <p className="error">{err}</p>}
      {d?.items.length === 0 && <Panel><p className="empty">No se ha detectado ningún monitor en este sistema.</p></Panel>}
      {d?.items.map((x) => <Screen key={x.device} x={x} change={change} />)}
      {d && <Panel title="Sincronización">
        <Specs items={[
          ["VRR de Windows", d.windowsVrr == null ? null : d.windowsVrr ? "Activado" : "Desactivado"],
          ["Presentación sin V-Sync (tearing)", d.tearingSupport == null ? null : d.tearingSupport ? "Admitida por la GPU" : "No admitida"],
          ["NVIDIA G-SYNC", null, "Su estado solo se consulta en NVIDIA App"],
          ["AMD FreeSync", null, "Su estado solo se consulta en AMD Adrenalin"],
          ["V-Sync", null, "Lo decide cada juego o el controlador"],
        ]} />
        <p className="muted">Con refresco variable activo, limita los FPS unos 3 por debajo de los Hz del monitor para mantenerte dentro del rango.</p>
      </Panel>}
      <Optimizations module="display" />
      {pending && <Keep {...pending} finish={finish} gone={() => { setPending(null); void reload(); }} />}
    </Page>
  );
}

function Screen({ x, change }: { x: Display; change: (d: Display, m: Mode) => void }) {
  const [res, setRes] = useState(`${x.current.w}x${x.current.h}`);
  useEffect(() => setRes(`${x.current.w}x${x.current.h}`), [x.current.w, x.current.h]);
  const all = [...new Set(x.modes.map((m) => `${m.w}x${m.h}`))];
  const hz = x.modes.filter((m) => `${m.w}x${m.h}` === res).sort((a, b) => a.hz - b.hz);
  const e = x.edid;
  const vrr = e && (e.hdmiVrr || e.freesync || (e.continuous && e.rangeHz && e.rangeHz[1] >= e.rangeHz[0] * 2));
  return (
    <Panel title={x.name} note={`${x.primary ? "Pantalla principal · " : ""}${x.connection} · ${x.gpu}`}>
      <div className="hz-now"><strong>{num(x.exactHz ?? x.current.hz)}<small>Hz</small></strong><span className="muted">{x.current.w}×{x.current.h}. Máximo a esta resolución: {x.maxHzCurrentRes} Hz{x.maxHz > x.maxHzCurrentRes ? `. A menor resolución llega a ${x.maxHz} Hz por límite del panel, el cable o la GPU` : ""}.</span></div>
      <div className="hz">
        <label>Resolución<select value={res} onChange={(ev) => setRes(ev.target.value)}>{all.map((r) => <option key={r} value={r}>{r.replace("x", " × ")}</option>)}</select></label>
        <div role="group" aria-label="Frecuencia de actualización">{hz.map((m) => {
          const on = m.hz === x.current.hz && m.w === x.current.w && m.h === x.current.h;
          return <button key={m.hz} className={on ? "on" : ""} aria-pressed={on} onClick={() => !on && change(x, m)}>{m.hz} Hz</button>;
        })}</div>
      </div>
      <p className="muted">Solo aparecen los modos que Windows confirma para este monitor, cable y GPU. Si falta una frecuencia, prueba un cable DisplayPort o HDMI 2.1.</p>
      <Specs items={[
        ["Refresco variable", e ? (vrr ? "El monitor lo declara" : "El monitor no lo declara") : null, "EDID no accesible"],
        ["Rango vertical", range(e?.rangeHz)], ["Rango FreeSync", range(e?.freesync), "No declarado"], ["Rango VRR de HDMI 2.1", range(e?.hdmiVrr), "No declarado"],
      ]} />
    </Panel>
  );
}

function Keep({ mode, seconds, finish, gone }: { mode: Mode; seconds: number; finish: (k: boolean) => void; gone: () => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  const [left, setLeft] = useState(seconds);
  const g = useRef(gone);
  g.current = gone;
  useEffect(() => {
    ref.current?.showModal();
    const t = setInterval(() => setLeft((l) => Math.max(0, l - 1)), 1000);
    const u = listen("display-reverted", () => g.current());
    return () => { clearInterval(t); void u.then((f) => f()); };
  }, []);
  return (
    <dialog ref={ref} aria-labelledby="keep" onCancel={(e) => { e.preventDefault(); finish(false); }}>
      <h2 id="keep">¿Se ve bien a {mode.hz} Hz?</h2>
      <div className="dialog-body"><p>Si no confirmas, en {left} segundos se vuelve al modo anterior.</p></div>
      <footer><button onClick={() => finish(false)}>Volver al anterior</button><button className="primary" onClick={() => finish(true)}>Conservar</button></footer>
    </dialog>
  );
}
