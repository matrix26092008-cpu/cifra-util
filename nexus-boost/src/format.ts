const nf = (d: number) => new Intl.NumberFormat("es-ES", { maximumFractionDigits: d, minimumFractionDigits: d });
const f = [nf(0), nf(1), nf(2)];

/** Número con decimales fijos, o null si no hay dato real. */
export const num = (v: number | null | undefined, d = 0) => (v == null || !Number.isFinite(v) ? null : f[d]!.format(v));
export const gb = (b: number, d = 1) => num(b / 2 ** 30, d)!;
export const size = (b: number) => (b >= 2 ** 30 ? `${gb(b)} GB` : `${num(b / 2 ** 20)} MB`);
export const ghz = (m: number | null | undefined) => (m == null ? null : `${num(m / 1000, 2)} GHz`);
export const speed = (m: number | null) => (m == null ? null : m >= 1000 ? `${num(m / 1000, 1)} Gbps` : `${num(m, m < 10 ? 1 : 0)} Mbps`);
export const time = (ts: number) => new Date(ts * 1000).toLocaleTimeString("es-ES", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
export const dateTime = (ts: number) => new Date(ts * 1000).toLocaleString("es-ES", { day: "2-digit", month: "short", hour: "2-digit", minute: "2-digit" });
export const ms = (v: number | null | undefined) => num(v, v != null && v < 10 ? 1 : 0);
export const cleanCpu = (s: string) => s.replace(/\((R|TM)\)/gi, "").replace(/\s+(CPU\s+)?@.*$/, "").replace(/\s+\d+-Core Processor/i, "").replace(/\s+/g, " ").trim();

/** Escala superior "redonda" para un eje que empieza en 0. */
export function niceMax(v: number): number {
  if (!(v > 0)) return 1;
  const p = 10 ** Math.floor(Math.log10(v));
  return [1, 2, 2.5, 5, 10].map((m) => m * p).find((m) => m >= v)!;
}

/** Divide una serie en tramos sin huecos: un dato ausente nunca se une con una línea. */
export function segments(v: (number | null)[]): [number, number][][] {
  const out: [number, number][][] = [];
  let cur: [number, number][] = [];
  v.forEach((y, i) => {
    if (y == null) {
      if (cur.length) out.push(cur);
      cur = [];
    } else cur.push([i, y]);
  });
  if (cur.length) out.push(cur);
  return out;
}

export const plural = (n: number, one: string, many: string) => `${n} ${n === 1 ? one : many}`;
