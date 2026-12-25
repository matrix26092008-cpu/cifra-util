import { useState, type ReactNode } from "react";
import { Check, ChevronDown, CircleAlert, Info, RotateCcw, ShieldCheck, TriangleAlert } from "lucide-react";
import { api, type Comparison, type Finding, type Optimization } from "./api";
import { ms, num } from "./format";
import { useLoad, useStore } from "./store";

export function Page({ title, intro, actions, children }: { title: string; intro: string; actions?: ReactNode; children: ReactNode }) {
  return (
    <div className="page">
      <header className="page-head"><div><h1>{title}</h1><p>{intro}</p></div>{actions && <div className="row">{actions}</div>}</header>
      {children}
    </div>
  );
}

export function Panel({ title, note, actions, children, className = "" }: { title?: string; note?: ReactNode; actions?: ReactNode; children: ReactNode; className?: string }) {
  return (
    <section className={`panel ${className}`}>
      {(title || actions) && <header><div>{title && <h2>{title}</h2>}{note && <p className="muted">{note}</p>}</div>{actions && <div className="row">{actions}</div>}</header>}
      {children}
    </section>
  );
}

/** Lista de datos. Un valor null se muestra como no disponible, con su motivo si se conoce. */
export function Specs({ items }: { items: [string, ReactNode | null | undefined, string?][] }) {
  return (
    <dl className="specs">
      {items.map(([k, v, why]) => (
        <div key={k}><dt>{k}</dt><dd className={v == null || v === "" ? "none" : ""}>{v == null || v === "" ? why ?? "No disponible" : v}</dd></div>
      ))}
    </dl>
  );
}

export function Button({ busy, children, ...p }: { busy?: boolean } & React.ButtonHTMLAttributes<HTMLButtonElement>) {
  return <button {...p} disabled={busy || p.disabled}>{busy && <span className="spin" />}{children}</button>;
}


const LEVEL = { critical: [CircleAlert, "Crítico"], warning: [TriangleAlert, "Aviso"], info: [Info, "Información"] } as const;

export function Findings({ items }: { items: Finding[] }) {
  if (!items.length) return <p className="empty"><ShieldCheck size={16} /> No se han detectado problemas de rendimiento.</p>;
  return (
    <ul className="findings">
      {items.map((f) => {
        const [Icon, label] = LEVEL[f.level];
        return <li key={f.title} className={f.level}><Icon size={16} aria-label={label} /><div><strong>{f.title}</strong><p>{f.detail}</p></div></li>;
      })}
    </ul>
  );
}

export const STATUS = { recommended: "Recomendada", available: "Disponible", applied: "Aplicada", incompatible: "No compatible" } as const;

export function OptRow({ o, control }: { o: Optimization; control?: ReactNode }) {
  const [open, setOpen] = useState(false);
  return (
    <li className={`opt ${o.status}`}>
      <div className="opt-main">
        <button className="opt-title" onClick={() => setOpen(!open)} aria-expanded={open}>
          <ChevronDown size={14} className={open ? "up" : ""} /><span>{o.title}</span>
        </button>
        <p>{o.status === "incompatible" ? o.incompatible : o.status === "applied" ? (o.byUs ? "Aplicada por NEXUS BOOST" : "Ya estaba así en Windows") : o.reason}</p>
        {open && (
          <div className="opt-more">
            <p>{o.description}</p>
            <p><b>Qué esperar.</b> {o.expect}</p>
            <p><b>Riesgo.</b> {o.risk}. {o.needsAdmin ? "Pide permiso de administrador. " : ""}{o.restart ? `${o.restart} para que tenga efecto. ` : ""}Reversible.</p>
          </div>
        )}
      </div>
      <span className={`tag ${o.status}`}>{o.status === "applied" && <Check size={12} />}{STATUS[o.status]}</span>
      {control}
    </li>
  );
}

/** Resumen de lo que se va a cambiar, para pedir autorización. */
export function ChangeSummary({ items }: { items: Optimization[] }) {
  return (
    <>
      <ul className="plain">{items.map((o) => <li key={o.id}><b>{o.title}</b>{o.restart ? ` · ${o.restart.toLowerCase()} para que tenga efecto` : ""}</li>)}</ul>
      <p>Antes de cambiar nada se guardan los valores actuales. Puedes deshacerlo cuando quieras con RESTORE DEFAULTS.</p>
      {items.some((o) => o.needsAdmin) && <p>Windows te pedirá permiso de administrador.</p>}
    </>
  );
}

export function Optimizations({ module, onChange }: { module: string; onChange?: () => void }) {
  const { confirm, run, session } = useStore();
  const [all, reload, err] = useLoad(() => api("optimizations"));
  const [busy, setBusy] = useState<string | null>(null);
  const act = async (o: Optimization) => {
    if (o.status !== "applied" && !(await confirm({ title: "¿Aplicar este ajuste?", body: <ChangeSummary items={[o]} />, action: "Aplicar" }))) return;
    setBusy(o.id);
    if (o.status === "applied") await run(api("revert", { id: o.id }), "Valor original restaurado");
    else await run(api("apply", { ids: [o.id] }).then((r) => { if (r[0]?.error) throw r[0].error; }), o.restart ? `Aplicado. ${o.restart} para que tenga efecto` : "Ajuste aplicado");
    await reload();
    setBusy(null);
    onChange?.();
  };
  return (
    <Panel title="Optimizaciones" note="Cada ajuste guarda su valor original y se puede deshacer por separado.">
      {err && <p className="error">{err}</p>}
      {!all && !err && <p className="empty"><span className="spin" /> Comprobando compatibilidad</p>}
      <ul className="opts">
        {all?.filter((o) => o.module === module).map((o) => (
          <OptRow key={o.id} o={o} control={
            o.status === "incompatible" || (o.status === "applied" && !o.byUs) ? null
              : <Button busy={busy === o.id} disabled={busy != null || (o.status === "applied" && session != null)} title={session && o.status === "applied" ? "Desactiva primero el perfil activo" : undefined} onClick={() => act(o)}>{o.status === "applied" ? <><RotateCcw size={14} /> Deshacer</> : "Aplicar"}</Button>
          } />
        ))}
      </ul>
    </Panel>
  );
}

const VERDICT = { improved: "Mejora medida", worse: "Peor", noise: "Sin cambio apreciable", insufficient: "Muestras insuficientes", info: "Solo informativo" } as const;

export function ComparisonTable({ rows }: { rows: Comparison[] }) {
  const v = (n: number | null, u: string) => (n == null ? "–" : `${u === "ms" ? ms(n) : num(n, u === "%" || u === "fps" ? 1 : 0)} ${u}`);
  return (
    <div className="table-wrap"><table>
      <thead><tr><th>Métrica</th><th className="r">Antes</th><th className="r">Después</th><th className="r">Cambio</th><th>Resultado</th></tr></thead>
      <tbody>{rows.map((c) => (
        <tr key={c.metric}><td>{c.metric}</td><td className="r">{v(c.before, c.unit)}</td><td className="r">{v(c.after, c.unit)}</td>
          <td className="r">{c.deltaPct == null ? "–" : `${c.deltaPct > 0 ? "+" : ""}${num(c.deltaPct, 1)} %`}</td><td><span className={`verdict ${c.verdict}`}>{VERDICT[c.verdict]}</span></td></tr>
      ))}</tbody>
    </table></div>
  );
}

export function ToolRow({ id }: { id: string | null }) {
  const { run } = useStore();
  const [tools] = useLoad(() => api("tools"));
  const t = tools?.find((x) => x.id === id);
  if (!t) return null;
  return (
    <div className="tool"><div><strong>{t.name}</strong><p>{t.purpose}</p></div>
      <span className="muted">{t.installed ? `Instalado${t.version ? ` · ${t.version}` : ""}` : "No instalado"}</span>
      <button onClick={() => run(api("openLink", { id: t.id }))}>Web oficial</button></div>
  );
}
