import { listen } from "@tauri-apps/api/event";
import { createContext, useCallback, useContext, useEffect, useRef, useState, type ReactNode } from "react";
import { api, type Hardware, type Metrics, type RunningGame, type Session, type Settings } from "./api";

export interface Confirm { title: string; body: ReactNode; action: string; danger?: boolean }
interface Toast { id: number; text: string; kind: "ok" | "error" | "warn" }

interface Store {
  hw: Hardware;
  live: Metrics[];
  now: Metrics | null;
  settings: Settings;
  setSettings: (s: Settings) => Promise<void>;
  session: Session | null;
  game: RunningGame | null;
  confirm: (c: Confirm) => Promise<boolean>;
  toast: (text: string, kind?: Toast["kind"]) => void;
  /** Ejecuta una acción, muestra su error y avisa al terminar bien. */
  run: <T>(p: Promise<T>, ok?: string | ((v: T) => string)) => Promise<T | null>;
}
const Ctx = createContext<Store | null>(null);
export const useStore = () => useContext(Ctx)!;

const KEEP = 120;
let toastId = 0;

export function Provider({ children }: { children: ReactNode }) {
  const [boot, setBoot] = useState<{ hw: Hardware } | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [live, setLive] = useState<Metrics[]>([]);
  const [settings, setS] = useState<Settings | null>(null);
  const [session, setSession] = useState<Session | null>(null);
  const [game, setGame] = useState<RunningGame | null>(null);
  const [toasts, setToasts] = useState<Toast[]>([]);
  const [ask, setAsk] = useState<(Confirm & { resolve: (v: boolean) => void }) | null>(null);

  const toast = useCallback((text: string, kind: Toast["kind"] = "ok") => {
    const id = ++toastId;
    setToasts((t) => [...t.slice(-3), { id, text, kind }]);
    setTimeout(() => setToasts((t) => t.filter((x) => x.id !== id)), kind === "ok" ? 4000 : 9000);
  }, []);
  const run = useCallback(async <T,>(p: Promise<T>, ok?: string | ((v: T) => string)) => {
    try {
      const v = await p;
      if (ok) toast(typeof ok === "string" ? ok : ok(v));
      return v;
    } catch (e) {
      toast(String(e), "error");
      return null;
    }
  }, [toast]);
  const confirm = useCallback((c: Confirm) => new Promise<boolean>((resolve) => setAsk({ ...c, resolve })), []);
  const setSettings = useCallback(async (s: Settings) => setS(await api("setSettings", { settings: s })), []);

  useEffect(() => {
    const subs = [
      listen<Metrics>("metrics", (e) => setLive((l) => [...l.slice(1 - KEEP), e.payload])),
      listen<Session | null>("session", (e) => setSession(e.payload)),
      listen<RunningGame | null>("game", (e) => setGame(e.payload)),
      listen<{ message: string }>("alert", (e) => toast(e.payload.message, "warn")),
      listen("display-reverted", () => toast("Sin confirmación: se ha vuelto al modo de pantalla anterior", "warn")),
    ];
    api("init").then((i) => {
      setS(i.settings);
      setSession(i.session);
      setGame(i.game);
      setLive(i.live.slice(-KEEP));
      setBoot({ hw: i.hardware });
    }, (e) => setError(String(e)));
    return () => subs.forEach((s) => void s.then((f) => f()));
  }, [toast]);

  if (error) return <div className="boot"><p>No se pudo iniciar el servicio de sistema.</p><code>{error}</code></div>;
  if (!boot || !settings) return <div className="boot"><span className="spin" /><p>Leyendo el hardware</p></div>;
  const close = (v: boolean) => {
    ask?.resolve(v);
    setAsk(null);
  };
  return (
    <Ctx.Provider value={{ hw: boot.hw, live, now: live.at(-1) ?? null, settings, setSettings, session, game, confirm, toast, run }}>
      {children}
      {ask && <Dialog {...ask} close={close} />}
      <div className="toasts" role="status" aria-live="polite">{toasts.map((t) => <div key={t.id} className={`toast ${t.kind}`}>{t.text}</div>)}</div>
    </Ctx.Provider>
  );
}

function Dialog({ title, body, action, danger, close }: Confirm & { close: (v: boolean) => void }) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => ref.current?.showModal(), []);
  return (
    <dialog ref={ref} aria-labelledby="dlg" onCancel={(e) => { e.preventDefault(); close(false); }}>
      <h2 id="dlg">{title}</h2>
      <div className="dialog-body">{body}</div>
      <footer>
        <button onClick={() => close(false)} autoFocus>Cancelar</button>
        <button className={danger ? "danger" : "primary"} onClick={() => close(true)}>{action}</button>
      </footer>
    </dialog>
  );
}

/** Carga datos al montar y permite recargarlos. */
export function useLoad<T>(load: () => Promise<T>): [T | null, () => Promise<void>, string | null] {
  const [v, set] = useState<T | null>(null);
  const [err, setErr] = useState<string | null>(null);
  const ref = useRef(load);
  ref.current = load;
  const reload = useCallback(async () => {
    try {
      set(await ref.current());
      setErr(null);
    } catch (e) {
      setErr(String(e));
    }
  }, []);
  useEffect(() => void reload(), [reload]);
  return [v, reload, err];
}
