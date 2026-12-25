import { RefreshCw, ShieldCheck } from "lucide-react";
import { useState } from "react";
import { api, type Process } from "./api";
import { num, size, plural } from "./format";
import { useLoad, useStore } from "./store";
import { Button, Panel } from "./ui";

interface Group { name: string; items: Process[]; mem: number; cpu: number; protected: string | null }

function group(ps: Process[]): Group[] {
  const m = new Map<string, Group>();
  for (const p of ps) {
    const g = m.get(p.name) ?? { name: p.name, items: [], mem: 0, cpu: 0, protected: null };
    g.items.push(p);
    g.mem += p.mem;
    g.cpu += p.cpu;
    g.protected ??= p.protected;
    m.set(p.name, g);
  }
  return [...m.values()];
}

export function Processes({ title, sort }: { title: string; sort: "cpu" | "mem" }) {
  const { confirm, run } = useStore();
  const [ps, reload, err] = useLoad(() => api("processes"));
  const [busy, setBusy] = useState(false);
  const [hide, setHide] = useState(true);
  const rows = group(ps ?? []).filter((g) => !hide || !g.protected).sort((a, b) => b[sort] - a[sort]).slice(0, 12);
  const refresh = async () => { setBusy(true); await reload(); setBusy(false); };
  const close = async (g: Group) => {
    const windowed = g.items.filter((p) => p.hasWindow);
    const force = windowed.length === 0;
    if (!(await confirm({
      title: `¿Cerrar ${g.name}?`,
      body: force ? <p>No tiene ninguna ventana abierta, así que se forzará el cierre de sus {plural(g.items.length, "proceso", "procesos")}. Se perderá lo que no hayas guardado en esa aplicación.</p> : <p>Se pedirá a la aplicación que se cierre, igual que al pulsar la X. Si tiene cambios sin guardar, te preguntará.</p>,
      action: force ? "Forzar cierre" : "Cerrar", danger: force,
    }))) return;
    setBusy(true);
    const targets = force ? g.items : windowed;
    // Al terminar un proceso pueden desaparecer sus hijos: que uno ya no exista no es un error.
    const r = await Promise.allSettled(targets.map((p) => api("closeProcess", { pid: p.pid, name: p.name, force })));
    const failed = r.find((x) => x.status === "rejected" && !String(x.reason).includes("ya no existe"));
    await run(failed ? Promise.reject((failed as PromiseRejectedResult).reason) : Promise.resolve(), `${g.name} cerrado`);
    await reload();
    setBusy(false);
  };
  return (
    <Panel title={title} actions={<>
      <label className="check"><input type="checkbox" checked={hide} onChange={(e) => setHide(e.target.checked)} /> Ocultar protegidos</label>
      <Button busy={busy} onClick={refresh}>{!busy && <RefreshCw size={14} />} Actualizar</Button></>}>
      {err && <p className="error">{err}</p>}
      {!ps && !err ? <p className="empty"><span className="spin" /> Midiendo procesos</p> : rows.length === 0 ? <p className="empty">No hay aplicaciones que se puedan cerrar.</p> : (
        <div className="table-wrap"><table>
          <thead><tr><th>Aplicación</th><th className="r">Procesos</th><th className="r">CPU</th><th className="r">Memoria</th><th /></tr></thead>
          <tbody>{rows.map((g) => (
            <tr key={g.name}><td>{g.name}</td><td className="r">{g.items.length}</td><td className="r">{num(g.cpu, 1)} %</td><td className="r">{size(g.mem)}</td>
              <td className="r">{g.protected ? <span className="muted"><ShieldCheck size={13} /> {g.protected}</span> : <button disabled={busy} onClick={() => close(g)}>Cerrar</button>}</td></tr>
          ))}</tbody></table></div>
      )}
    </Panel>
  );
}
