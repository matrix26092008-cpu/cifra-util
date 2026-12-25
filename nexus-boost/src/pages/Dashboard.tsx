import { Check, RotateCcw, Zap } from "lucide-react";
import { listen } from "@tauri-apps/api/event";
import { useEffect, useState } from "react";
import { api, type Boost, type Finding, type Optimization, type Status } from "../api";
import type { Go } from "../App";
import { Spark } from "../Chart";
import { cleanCpu, gb, ms, num, plural } from "../format";
import { useLoad, useStore } from "../store";
import { Button, ChangeSummary, ComparisonTable, Findings, OptRow, Panel, Specs, STATUS } from "../ui";

const STEPS: [string, string][] = [["os", "Sistema operativo"], ["cpu", "Procesador"], ["gpu", "Tarjeta gráfica"], ["ram", "Memoria RAM"], ["net", "Adaptador de red"], ["display", "Monitor"], ["procs", "Procesos en segundo plano"], ["temps", "Temperaturas y medición inicial"], ["findings", "Problemas de rendimiento"], ["optimizations", "Optimizaciones compatibles"]];
type Phase = "idle" | "analyzing" | "ready" | "applying" | "done";

export function useRestore(after?: () => void) {
  const { confirm, run } = useStore();
  return async () => {
    if (!(await confirm({ title: "¿Restaurar los valores originales?", body: <p>Se desactivará el perfil activo y se desharán todos los cambios hechos por NEXUS BOOST: energía, Windows, red, pantalla e inicio automático.</p>, action: "Restaurar todo", danger: true }))) return;
    await run(api("restoreDefaults"), (r) => (r.restored ? plural(r.restored, "valor restaurado", "valores restaurados") : "No había cambios que restaurar"));
    after?.();
  };
}

export function Dashboard({ go }: { go: Go }) {
  const { hw, live, now, settings, confirm, run } = useStore();
  const [phase, setPhase] = useState<Phase>("idle");
  const [steps, setSteps] = useState<Record<string, string>>({});
  const [result, setResult] = useState<{ findings: Finding[]; optimizations: Optimization[]; baseline: number } | null>(null);
  const [picked, setPicked] = useState<Set<string>>(new Set());
  const [boost, setBoost] = useState<Boost | null>(null);
  const [health, reloadHealth] = useLoad(() => api("health"));
  const restore = useRestore(() => { setPhase("idle"); setResult(null); setBoost(null); void reloadHealth(); });

  useEffect(() => {
    const u = listen<{ id: string; detail: string }>("autoboost", (e) => setSteps((s) => ({ ...s, [e.payload.id]: e.payload.detail })));
    return () => void u.then((f) => f());
  }, []);

  const analyze = async () => {
    setSteps({});
    setBoost(null);
    setPhase("analyzing");
    const r = await run(api("analyze"));
    if (!r) return setPhase("idle");
    setResult(r);
    setPicked(new Set(r.optimizations.filter((o) => o.status === "recommended").map((o) => o.id)));
    setPhase("ready");
  };
  const apply = async () => {
    const items = result!.optimizations.filter((o) => picked.has(o.id));
    if (!(await confirm({ title: `¿Aplicar ${plural(items.length, "optimización", "optimizaciones")}?`, body: <ChangeSummary items={items} />, action: "Autorizar y aplicar" }))) return;
    setPhase("applying");
    const b = await run(api("boost", { ids: items.map((o) => o.id), baseline: result!.baseline }));
    if (!b) return setPhase("ready");
    setBoost(b);
    setResult({ ...result!, optimizations: b.optimizations });
    setPicked(new Set());
    setPhase("done");
  };

  const g = now?.gpus.find((m) => !hw.gpus.find((x) => x.id === m.id)?.integrated) ?? now?.gpus[0];
  const gpu = hw.gpus.find((x) => x.id === g?.id) ?? hw.gpus[0];
  const ram = now ? (now.ramUsed / now.ramTotal) * 100 : null;
  const critical = health?.filter((f) => f.level === "critical").length ?? 0;
  const warnings = health?.filter((f) => f.level === "warning").length ?? 0;
  const [tone, state] = !health ? ["", "Comprobando el equipo"] : critical ? ["critical", plural(critical, "problema importante", "problemas importantes")] : warnings ? ["warning", plural(warnings, "aviso que revisar", "avisos que revisar")] : ["good", "Todo en orden"];
  const running = phase === "analyzing" || phase === "applying";
  const done = STEPS.filter(([id]) => id in steps).length;

  return (
    <div className="page">
      <section className="hero">
        <div>
          <p className={`state ${tone}`}><i />{state}</p>
          <h1>{phase === "analyzing" ? "Analizando tu equipo" : phase === "applying" ? (steps.measure ? "Midiendo el resultado" : "Aplicando los ajustes") : phase === "ready" ? "Análisis terminado" : phase === "done" ? "Ajustes aplicados" : "Listo para optimizar"}</h1>
          <p className="muted">{phase === "idle" ? "Auto Boost analiza el hardware, propone ajustes compatibles y solo aplica los que autorices." : phase === "analyzing" ? "Incluye 8 segundos de medición para poder comparar después." : phase === "ready" ? "Revisa la selección antes de aplicarla." : phase === "applying" ? "Se guardan los valores originales antes de cada cambio." : "Puedes deshacer cualquier cambio en todo momento."}</p>
        </div>
        <div className="hero-actions">
          <button className={`boost ${running ? "busy" : ""}`} disabled={running} onClick={analyze}><Zap size={20} />{running ? "TRABAJANDO" : phase === "idle" ? "AUTO BOOST" : "VOLVER A ANALIZAR"}</button>
          <button className="quiet" disabled={running} onClick={restore}><RotateCcw size={14} /> RESTORE DEFAULTS</button>
        </div>
        {phase === "analyzing" && <div className="progress"><i style={{ transform: `scaleX(${done / STEPS.length})` }} /></div>}
      </section>

      {phase === "analyzing" && (
        <Panel><ol className="steps">{STEPS.map(([id, label], i) => (
          <li key={id} className={id in steps ? "ok" : i === done ? "now" : ""}>{id in steps ? <Check size={15} /> : i === done ? <span className="spin" /> : <span className="todo" />}<span>{label}</span><em>{steps[id]}</em></li>
        ))}</ol></Panel>
      )}

      {boost && (
        <Panel title="Resultado" note={boost.restart ? "Algunos cambios necesitan reiniciar Windows: vuelve a medir después." : undefined}>
          {boost.outcomes.filter((o) => o.error).map((o) => <p key={o.id} className="error">{o.label}: {o.error}</p>)}
          <p>{plural(boost.outcomes.filter((o) => !o.error && o.changed).length, "ajuste aplicado y verificado", "ajustes aplicados y verificados")}.</p>
          {boost.comparison && <>
            <ComparisonTable rows={boost.comparison} />
            <p className="muted">Medición en reposo de 8 segundos. {boost.comparison.some((c) => c.verdict === "improved") ? "Solo se marca como mejora lo que supera el ruido de la medida." : "No se ha medido una mejora clara en reposo."} Para comprobar el efecto en un juego, compara dos mediciones en Monitorización.</p>
          </>}
        </Panel>
      )}

      {result && !running && <>
        <Panel title="Diagnóstico"><Findings items={result.findings} /></Panel>
        <Panel title="Optimizaciones" actions={phase !== "done" || picked.size ? <Button className="primary" disabled={!picked.size} onClick={apply}>Aplicar {picked.size || ""} seleccionada{picked.size === 1 ? "" : "s"}</Button> : undefined}>
          {(["recommended", "available", "applied", "incompatible"] as Status[]).map((s) => {
            const items = result.optimizations.filter((o) => o.status === s);
            return items.length > 0 && (
              <div key={s} className="group"><h3>{STATUS[s]}s <span>{items.length}</span></h3>
                <ul className="opts">{items.map((o) => <OptRow key={o.id} o={o} control={s === "recommended" || s === "available" ? (
                  <input type="checkbox" aria-label={`Seleccionar ${o.title}`} checked={picked.has(o.id)} onChange={(e) => { const n = new Set(picked); if (e.target.checked) n.add(o.id); else n.delete(o.id); setPicked(n); }} />
                ) : null} />)}</ul></div>
            );
          })}
        </Panel>
      </>}

      <div className="tiles">
        <Tile label="CPU" value={num(now?.cpu.usage)} unit="%" sub={now?.cpu.temp != null ? `${num(now.cpu.temp)} °C` : "Sin sensor de temperatura"} hot={(now?.cpu.temp ?? 0) >= settings.cpuLimit} values={live.map((m) => m.cpu.usage)} max={100} onClick={() => go("cpu")} />
        <Tile label="GPU" value={num(g?.usage)} unit="%" sub={g?.temp != null ? `${num(g.temp)} °C` : "Sin sensor de temperatura"} hot={(g?.temp ?? 0) >= settings.gpuLimit} values={live.map((m) => m.gpus.find((x) => x.id === g?.id)?.usage ?? null)} max={100} onClick={() => go("gpu")} />
        <Tile label="RAM" value={num(ram)} unit="%" sub={now ? `${gb(now.ramUsed)} de ${gb(now.ramTotal)} GB` : ""} values={live.map((m) => (m.ramUsed / m.ramTotal) * 100)} max={100} onClick={() => go("ram")} />
        <Tile label="Ping" value={ms(now?.net.ping)} unit="ms" sub={now?.net.jitter != null ? `Jitter ${ms(now.net.jitter)} ms · Pérdida ${num(now.net.loss) ?? "–"} %` : settings.pingEnabled ? "Sin respuesta" : "Sonda desactivada"} values={live.map((m) => m.net.ping)} onClick={() => go("wifi")} />
      </div>

      <div className="cols">
        <Panel title="Tu equipo"><System gpu={gpu?.model} /></Panel>
        {!result && <Panel title="Estado"><Findings items={health ?? []} /></Panel>}
      </div>
    </div>
  );
}

function System({ gpu }: { gpu?: string }) {
  const { hw, now } = useStore();
  const [net] = useLoad(() => api("network"));
  const [disp] = useLoad(() => api("displays"));
  const d = disp?.items.find((x) => x.primary);
  const mod = hw.ram.modules[0];
  return <Specs items={[
    ["Sistema", hw.os],
    ["Procesador", cleanCpu(hw.cpu.model)],
    ["Tarjeta gráfica", gpu, "No detectada"],
    ["Memoria instalada", `${gb(hw.ram.totalBytes, 0)} GB${mod?.kind ? ` ${mod.kind}` : ""}${mod?.configuredMts ? ` a ${mod.configuredMts} MT/s` : ""}`],
    ["Conexión", net && (net.connected ? `${{ wifi: "WiFi", ethernet: "Ethernet" }[net.kind] ?? "Otra"} · ${net.adapter}` : "Sin conexión"), "Comprobando"],
    ["Monitor", d && `${d.name} · ${d.current.w}×${d.current.h}`, "No detectado"],
    ["Frecuencia del monitor", (now?.hz ?? d?.current.hz) != null ? `${num(now?.hz ?? d?.current.hz)} Hz${d ? ` · máximo ${d.maxHz} Hz` : ""}` : null],
  ]} />;
}

function Tile({ label, value, unit, sub, values, max, hot, onClick }: { label: string; value: string | null; unit: string; sub: string; values: (number | null)[]; max?: number; hot?: boolean; onClick: () => void }) {
  return (
    <button className="tile" onClick={onClick}>
      <span className="tile-label">{label}</span>
      <strong>{value ?? "–"}<small>{value != null && unit}</small></strong>
      <span className={hot ? "hot-text" : "muted"}>{sub}</span>
      <Spark values={values} max={max} />
    </button>
  );
}
