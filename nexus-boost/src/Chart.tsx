import { useId, useLayoutEffect, useRef, useState } from "react";
import { niceMax, num, segments, time } from "./format";

export interface Series { name: string; color: string; values: (number | null)[] }

/** Líneas en el tiempo con cursor. Los huecos sin datos se dejan en blanco. */
export function Chart({ title, unit, series, ts, max, height = 150, digits = 0, empty = "Sin datos de esta métrica", limit }: {
  title: string; unit: string; series: Series[]; ts: number[]; max?: number; height?: number; digits?: number; empty?: string; limit?: number;
}) {
  const box = useRef<HTMLDivElement>(null);
  const [w, setW] = useState(400);
  const [hover, setHover] = useState<number | null>(null);
  const id = useId();
  useLayoutEffect(() => {
    const o = new ResizeObserver(([e]) => setW(e!.contentRect.width));
    o.observe(box.current!);
    return () => o.disconnect();
  }, []);
  const n = ts.length;
  const all = series.flatMap((s) => s.values).filter((v): v is number => v != null);
  const top = max ?? niceMax(Math.max(...all, 0) * 1.05);
  const [L, R, T, B] = [34, 8, 8, 18];
  const x = (i: number) => L + (n < 2 ? 0 : (i / (n - 1)) * (w - L - R));
  const y = (v: number) => T + (1 - Math.min(v, top) / top) * (height - T - B);
  const at = hover != null && hover < n ? hover : null;
  const shown = at ?? n - 1;
  return (
    <figure className="chart">
      <figcaption>
        <span>{title}</span>
        <span className="legend">{series.map((s) => (
          <span key={s.name}>{series.length > 1 && <i style={{ background: s.color }} />}{series.length > 1 && <em>{s.name}</em>}<b>{num(s.values[shown], digits) ?? "–"}</b> {unit}</span>
        ))}</span>
      </figcaption>
      <div ref={box} style={{ height }}
        onPointerMove={(e) => {
          const r = e.currentTarget.getBoundingClientRect();
          setHover(n ? Math.max(0, Math.min(n - 1, Math.round(((e.clientX - r.left - L) / (w - L - R)) * (n - 1)))) : null);
        }}
        onPointerLeave={() => setHover(null)}>
        {all.length === 0 ? <p className="chart-empty">{empty}</p> : (
          <svg width={w} height={height} role="img" aria-label={`${title}: ${series.map((s) => `${s.name} ${num(s.values[n - 1], digits) ?? "sin dato"} ${unit}`).join(", ")}`}>
            <defs><linearGradient id={id} x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor={series[0]!.color} stopOpacity=".18" /><stop offset="1" stopColor={series[0]!.color} stopOpacity="0" /></linearGradient></defs>
            {[0, 0.5, 1].map((f) => <g key={f}><line x1={L} x2={w - R} y1={y(top * f)} y2={y(top * f)} className="grid" /><text x={L - 6} y={y(top * f) + 3.5} textAnchor="end">{num(top * f, top < 5 ? 1 : 0)}</text></g>)}
            {n > 1 && <><text x={L} y={height - 3}>{time(ts[0]!)}</text><text x={w - R} y={height - 3} textAnchor="end">{time(ts[n - 1]!)}</text></>}
            {limit != null && limit <= top && <line x1={L} x2={w - R} y1={y(limit)} y2={y(limit)} className="limit"><title>Límite configurado</title></line>}
            {series.map((s) => segments(s.values).map((seg) => {
              const d = seg.map(([i, v]) => `${x(i).toFixed(1)},${y(v).toFixed(1)}`).join("L");
              const [a, b] = [x(seg[0]![0]), x(seg.at(-1)![0])];
              return <g key={`${s.name}${seg[0]![0]}`}>
                {series.length === 1 && <path d={`M${a},${y(0)}L${d}L${b},${y(0)}Z`} fill={`url(#${id})`} />}
                {seg.length === 1 ? <circle cx={a} cy={y(seg[0]![1])} r="2" fill={s.color} /> : <path d={`M${d}`} fill="none" stroke={s.color} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" />}
              </g>;
            }))}
            {at != null && <><line x1={x(at)} x2={x(at)} y1={T} y2={height - B} className="cursor" />
              <text x={Math.min(Math.max(x(at), L + 28), w - R - 28)} y={height - 3} textAnchor="middle" className="cursor-time">{time(ts[at]!)}</text>
              {series.map((s) => s.values[at] != null && <circle key={s.name} cx={x(at)} cy={y(s.values[at]!)} r="4" fill={s.color} className="dot" />)}</>}
          </svg>
        )}
      </div>
    </figure>
  );
}

export function Spark({ values, max, color = "var(--blue)" }: { values: (number | null)[]; max?: number; color?: string }) {
  const nums = values.filter((v): v is number => v != null);
  if (nums.length < 2) return <svg className="spark" />;
  const top = max ?? Math.max(...nums, 1) * 1.1;
  return (
    <svg className="spark" viewBox="0 0 100 28" preserveAspectRatio="none" aria-hidden>
      {segments(values).map((s) => <polyline key={s[0]![0]} points={s.map(([i, v]) => `${(i / (values.length - 1)) * 100},${27 - (Math.min(v, top) / top) * 26}`).join(" ")} fill="none" stroke={color} strokeWidth="1.5" vectorEffect="non-scaling-stroke" />)}
    </svg>
  );
}
