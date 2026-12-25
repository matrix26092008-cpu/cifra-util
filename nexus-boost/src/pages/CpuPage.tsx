import { api } from "../api";
import { Chart } from "../Chart";
import { cleanCpu, ghz, num } from "../format";
import { useLoad, useStore } from "../store";
import { Optimizations, Page, Panel, Specs, ToolRow } from "../ui";
import { Processes } from "../Processes";

const OC: Record<string, string> = { yes: "Compatible", no: "No compatible", unknown: "Sin confirmar" };

export function CpuPage() {
  const { hw, live, now, settings } = useStore();
  const [oc] = useLoad(() => api("overclock"));
  const c = now?.cpu;
  const ts = live.map((m) => m.ts);
  return (
    <Page title="CPU Boost" intro={cleanCpu(hw.cpu.model)}>
      <div className="cols">
        <Panel><Chart title="Uso" unit="%" max={100} ts={ts} series={[{ name: "CPU", color: "var(--s1)", values: live.map((m) => m.cpu.usage) }]} /></Panel>
        <Panel><Chart title="Temperatura" unit="°C" max={110} limit={settings.cpuLimit} ts={ts} series={[{ name: "CPU", color: "var(--s1)", values: live.map((m) => m.cpu.temp) }]} empty="El sensor de esta CPU no es accesible. Más abajo se explica cómo leerlo" /></Panel>
      </div>
      <Panel title="Procesador">
        <Specs items={[
          ["Fabricante", hw.cpu.vendor], ["Placa base", hw.board],
          ["Núcleos / hilos", `${hw.cpu.cores} / ${hw.cpu.threads}`],
          ["Frecuencia actual", ghz(c?.mhz)], ["Frecuencia base", ghz(hw.cpu.baseMhz)],
          ["Máxima anunciada", ghz(hw.cpu.maxMhz), "El procesador no la publica"],
          ["Consumo", c?.powerW != null ? `${num(c.powerW, 1)} W` : null, "Sin medidor accesible"],
          ["Límite de rendimiento", c?.throttling == null ? null : c.throttling ? `Limitada al ${num(c.limitPct)} %` : "Sin límite activo"],
          ["Origen de la temperatura", c?.tempSource, "Ninguno"],
        ]} />
        {hw.canOptimize && c?.tempSource !== "LibreHardwareMonitor" && <>
          <p className="muted">Para leer la temperatura exacta y el consumo hace falta LibreHardwareMonitor, abierto y con la opción «Remote Web Server» activada (puerto 8085). NEXUS BOOST lo detecta solo.</p>
          <ToolRow id="lhm" /></>}
      </Panel>
      <Optimizations module="cpu" />
      <Processes title="Procesos con más uso de CPU" sort="cpu" />
      <Panel title="Overclock" note="NEXUS BOOST no cambia frecuencias ni voltajes. Comprueba la compatibilidad y te remite a la herramienta oficial.">
        {oc && <>
          <Specs items={[["Procesador", <>{OC[oc.cpu]}. {oc.cpuReason}</>], ["Memoria", <>{oc.memory === "yes" ? "Margen detectado" : "Sin confirmar"}. {oc.memoryReason}</>]]} />
          <ToolRow id={oc.cpuTool} /></>}
      </Panel>
    </Page>
  );
}
