import { invoke } from "@tauri-apps/api/core";

type N = number | null;

export interface Gpu { id: string; vendor: string; model: string; integrated: boolean; vramBytes: number; sharedBytes: number; driverVersion: string | null; driverDate: string | null; hagsSupported: boolean | null; hagsEnabled: boolean | null }
export interface RamModule { slot: string; sizeMb: number; kind: string | null; ratedMts: N; configuredMts: N; manufacturer: string | null; part: string | null }
export interface Hardware {
  os: string; osBuild: number; board: string; isLaptop: boolean; elevated: boolean; canOptimize: boolean;
  cpu: { vendor: string; model: string; cores: number; threads: number; baseMhz: N; maxMhz: N };
  gpus: Gpu[]; ram: { totalBytes: number; modules: RamModule[]; slots: number };
}
export interface GpuMetrics { id: string; usage: N; temp: N; clockMhz: N; memClockMhz: N; vramUsed: N; powerW: N; powerPct: N; fanRpm: N; limits: string[]; thermalLimit: boolean }
export interface Metrics {
  ts: number; ramUsed: number; ramTotal: number; onBattery: boolean; hz: N;
  cpu: { usage: N; mhz: N; temp: N; tempSource: string | null; powerW: N; limitPct: N; throttling: boolean | null };
  gpus: GpuMetrics[];
  net: { target: string; method: string; ping: N; jitter: N; loss: N };
  fps: { process: string; fps: number; low1: N; frameMs: number } | null;
}
export interface Settings { cpuLimit: number; gpuLimit: number; pingEnabled: boolean; pingTarget: string; intervalMs: number; historyDays: number; alerts: boolean; autoProfile: string; keepApps: string[] }
export interface Session { id: string; profile: string; game: string | null; automatic: boolean; started: number; eco: unknown[]; notes: string[] }
export interface Game { id: string; name: string; source: string; path: string }
export interface RunningGame { game: Game; pid: number; exe: string }
export type Status = "recommended" | "available" | "applied" | "incompatible";
export interface Optimization { id: string; module: string; title: string; description: string; expect: string; risk: string; needsAdmin: boolean; restart: string | null; recommended: boolean; reason: string; incompatible: string | null; status: Status; byUs: boolean }
export interface Finding { level: "critical" | "warning" | "info"; module: string; title: string; detail: string }
export interface Comparison { metric: string; unit: string; before: N; after: N; deltaPct: N; verdict: "improved" | "worse" | "noise" | "insufficient" | "info" }
export interface Outcome { id: string; label: string; changed: number; error: string | null }
export interface Boost { outcomes: Outcome[]; comparison: Comparison[] | null; restart: boolean; optimizations: Optimization[] }
export interface Process { pid: number; name: string; path: string | null; mem: number; cpu: number; hasWindow: boolean; protected: string | null }
export interface StartupItem { id: string; name: string; command: string; scope: string; enabled: boolean; needsAdmin: boolean }
export interface Network {
  connected: boolean; name: string; adapter: string; manufacturer: string | null; kind: string; linkMbps: N; ipv4: string | null; gateway: string | null;
  dns: string[]; dnsIsManual: boolean; driverVersion: string | null; driverDate: string | null; ethernetAvailable: boolean;
  wifi: { ssid: string | null; signalPct: number; rssi: N; band: string | null; channel: N; standard: string | null; overlapping: N; note: string | null } | null;
}
export interface Latency { target: string; method: string; ping: N; jitter: N; loss: number }
export interface NetworkTest { ts: number; internet: Latency; gateway: Latency | null; downMbps: N; upMbps: N; loadedPing: N; errors: string[]; advice: string[] }
export interface DnsResult { id: string; name: string; servers: string; ms: N; ok: number; total: number; current: boolean }
export interface Mode { w: number; h: number; hz: number }
type Range = [number, number] | null;
export interface Display { device: string; name: string; primary: boolean; gpu: string; connection: string; current: Mode; exactHz: N; modes: Mode[]; maxHz: number; maxHzCurrentRes: number; edid: { rangeHz: Range; freesync: Range; hdmiVrr: Range; continuous: boolean } | null }
export interface Displays { items: Display[]; windowsVrr: boolean | null; tearingSupport: boolean | null }
export interface Tool { id: string; name: string; purpose: string; installed: boolean; version: string | null }
export interface Overclock { cpu: string; cpuReason: string; cpuTool: string | null; memory: string; memoryReason: string; gpuReason: string; gpuTool: string | null }
export interface HistoryPoint { ts: number; cpu: N; gpu: N; ram: N; cpuTemp: N; gpuTemp: N; ping: N; jitter: N; loss: N; fps: N; hz: N }
export interface Benchmark { id: number; ts: number; label: string; game: string | null; seconds: number; fps: number[] }
export interface JournalEntry { id: number; ts: number; optId: string; label: string; session: string | null; status: string; original: { k: string; v?: unknown }; applied: { k: string; v?: unknown }; target: Record<string, unknown> }
export interface LogEvent { id: number; ts: number; level: string; kind: string; message: string }
export interface Revert { restored: number; skipped: string[] }

interface Methods {
  init: [void, { hardware: Hardware; settings: Settings; session: Session | null; game: RunningGame | null; live: Metrics[] }];
  network: [void, Network];
  displays: [void, Displays];
  optimizations: [void, Optimization[]];
  health: [void, Finding[]];
  analyze: [void, { findings: Finding[]; optimizations: Optimization[]; baseline: number }];
  boost: [{ ids: string[]; baseline: number }, Boost];
  apply: [{ ids: string[] }, Outcome[]];
  revert: [{ id: string }, Revert];
  restoreDefaults: [void, Revert];
  restoreNetwork: [void, Revert];
  journal: [void, JournalEntry[]];
  events: [void, LogEvent[]];
  processes: [void, Process[]];
  closeProcess: [{ pid: number; name: string; force: boolean }, null];
  startup: [void, StartupItem[]];
  setStartup: [{ id: string; enabled: boolean }, unknown];
  networkTest: [{ speed: boolean }, NetworkTest];
  networkTests: [void, NetworkTest[]];
  dnsBenchmark: [void, DnsResult[]];
  setDns: [{ id: string; custom?: string }, unknown];
  setDisplay: [{ device: string; mode: Mode }, { seconds: number }];
  confirmDisplay: [{ keep: boolean }, unknown];
  games: [{ refresh: boolean }, Game[]];
  addGame: [{ path: string }, Game[]];
  removeGame: [{ id: string }, Game[]];
  setQos: [{ exe: string; on: boolean }, unknown];
  qos: [void, string[]];
  startProfile: [{ profile: string }, Session];
  stopProfile: [void, null];
  fpsStatus: [void, { elevated: boolean; active: boolean; error: string | null }];
  overclock: [void, Overclock];
  tools: [void, Tool[]];
  openLink: [{ id: string }, null];
  history: [{ minutes: number }, HistoryPoint[]];
  capture: [{ label: string; seconds: number }, Benchmark];
  benchmarks: [void, Benchmark[]];
  deleteBenchmark: [{ id: number }, null];
  compare: [{ before: number; after: number }, Comparison[]];
  setSettings: [{ settings: Settings }, Settings];
  exportBackup: [void, string];
}

export function api<K extends keyof Methods>(method: K, ...a: Methods[K][0] extends void ? [] : [Methods[K][0]]): Promise<Methods[K][1]> {
  return invoke("api", { method, args: a[0] ?? {} });
}
export const restartAsAdmin = () => invoke<void>("restart_as_admin");
