import { useState } from "react";
import { api } from "../api";
import { Chart } from "../Chart";
import { gb, num } from "../format";
import { useLoad, useStore } from "../store";
import { Findings, Optimizations, Page, Panel, Specs, ToolRow } from "../ui";

export function GpuPage() {
  const { hw, live, now, settings, run } = useStore();
  const [sel, setSel] = useState(() => (hw.gpus.find((g) => !g.integrated) ?? hw.gpus[0])?.id);
  const [oc] = useLoad(() => api("overclock"));
  const [health] = useLoad(() => api("health"));
  const gpu = hw.gpus.find((g) => g.id === sel);
  const m = now?.gpus.find((g) => g.id === sel);
  const ts = live.map((x) => x.ts);
  const val = (k: "usage" | "temp") => live.map((x) => x.gpus.find((g) => g.id === sel)?.[k] ?? null);
  if (!gpu) return <Page title="GPU Boost" intro="No se ha detectado ninguna tarjeta gráfica."><Optimizations module="gpu" /></Page>;
  const total = gpu.integrated ? gpu.sharedBytes : gpu.vramBytes;
  return (
    <Page title="GPU Boost" intro={gpu.model} actions={hw.gpus.length > 1 && <div className="seg">{hw.gpus.map((g) => <button key={g.id} className={g.id === sel ? "on" : ""} onClick={() => setSel(g.id)}>{g.vendor}{g.integrated ? " integrada" : ""}</button>)}</div>}>
      <div className="cols">
        <Panel><Chart title="Uso" unit="%" max={100} ts={ts} series={[{ name: "GPU", color: "var(--s1)", values: val("usage") }]} /></Panel>
        <Panel><Chart title="Temperatura" unit="°C" max={110} limit={settings.gpuLimit} ts={ts} series={[{ name: "GPU", color: "var(--s1)", values: val("temp") }]} empty="El controlador no publica la temperatura" /></Panel>
      </div>
      <Panel title="Tarjeta gráfica">
        <Specs items={[
          ["Fabricante", `${gpu.vendor}${gpu.integrated ? " (integrada)" : ""}`],
          ["Frecuencia", m?.clockMhz != null ? `${num(m.clockMhz)} MHz` : null],
          ["Frecuencia de memoria", m?.memClockMhz != null ? `${num(m.memClockMhz)} MHz` : null],
          [gpu.integrated ? "Memoria compartida en uso" : "VRAM en uso", m?.vramUsed != null ? `${gb(m.vramUsed)} de ${gb(total, 0)} GB` : null],
          ["Consumo", m?.powerW != null ? `${num(m.powerW)} W` : m?.powerPct != null ? `${num(m.powerPct)} % de su límite` : null, "El controlador no lo publica"],
          ["Ventilador", m?.fanRpm != null ? `${num(m.fanRpm)} RPM` : null],
          ["Limitaciones activas", m?.limits.length ? m.limits.join(", ") : gpu.vendor === "NVIDIA" && m?.powerW != null ? "Ninguna" : null, "Solo se publica en NVIDIA"],
          ["Controlador", gpu.driverVersion && `${gpu.driverVersion}${gpu.driverDate ? ` · ${gpu.driverDate}` : ""}`],
        ]} />
      </Panel>
      {health && <Panel title="Diagnóstico"><Findings items={health.filter((f) => f.module === "gpu")} /></Panel>}
      <Optimizations module="gpu" />
      <Panel title="Ajustes del fabricante y overclock" note="Estos ajustes solo se pueden cambiar en el software oficial. NEXUS BOOST no aplica overclock ni modifica voltajes.">
        <ul className="plain">
          {gpu.vendor === "NVIDIA" && <><li><b>Modo de latencia baja:</b> usa NVIDIA Reflex dentro del juego si lo ofrece; si no, «Activado» en el panel de NVIDIA.</li><li><b>G-SYNC:</b> actívalo junto con un límite de FPS unos 3 por debajo de los Hz del monitor.</li></>}
          {gpu.vendor === "AMD" && <><li><b>Radeon Anti-Lag:</b> reduce la latencia cuando la GPU va al límite.</li><li><b>FreeSync:</b> actívalo en Adrenalin y en el menú del monitor.</li></>}
          {gpu.vendor === "Intel" && !gpu.integrated && <li><b>Resizable BAR:</b> las Intel Arc lo necesitan activo en la BIOS para rendir bien.</li>}
          <li><b>Escalado (DLSS, FSR, XeSS):</b> en modo Calidad es lo que más FPS aporta cuando el límite es la GPU.</li>
        </ul>
        {oc && <><p className="muted">{oc.gpuReason}</p><ToolRow id={oc.gpuTool} /><ToolRow id="afterburner" /></>}
        {hw.canOptimize && <div className="row"><button onClick={() => run(api("openLink", { id: "win-graphics" }))}>Abrir los gráficos de Windows</button></div>}
      </Panel>
    </Page>
  );
}
