import { Activity, Cpu, Gamepad2, Gauge, LayoutDashboard, MemoryStick, Monitor, Settings2, Wifi } from "lucide-react";
import { useState } from "react";
import { useStore } from "./store";
import { CpuPage } from "./pages/CpuPage";
import { Dashboard } from "./pages/Dashboard";
import { DisplayPage } from "./pages/DisplayPage";
import { GamePage, PROFILE } from "./pages/GamePage";
import { GpuPage } from "./pages/GpuPage";
import { MonitorPage } from "./pages/MonitorPage";
import { RamPage } from "./pages/RamPage";
import { SettingsPage } from "./pages/SettingsPage";
import { WifiPage } from "./pages/WifiPage";

const NAV = [
  ["dashboard", "Dashboard", LayoutDashboard, Dashboard],
  ["cpu", "CPU Boost", Cpu, CpuPage],
  ["gpu", "GPU Boost", Gauge, GpuPage],
  ["ram", "RAM Boost", MemoryStick, RamPage],
  ["wifi", "WiFi Boost", Wifi, WifiPage],
  ["display", "Display Boost", Monitor, DisplayPage],
  ["game", "Game Mode", Gamepad2, GamePage],
  ["monitor", "Monitorización", Activity, MonitorPage],
  ["settings", "Configuración", Settings2, SettingsPage],
] as const;
export type Go = (id: string) => void;

export function App() {
  const [page, setPage] = useState<string>("dashboard");
  const { session, game } = useStore();
  const Current = NAV.find((n) => n[0] === page)![3];
  return (
    <div className="app">
      <nav aria-label="Secciones">
        <div className="brand"><svg viewBox="0 0 32 32" aria-hidden><path d="M7 25V7h4.4L20.6 19V7H25v18h-4.400L11.400 13v12z" fill="var(--blue)" /></svg><span>NEXUS <b>BOOST</b></span></div>
        <ul>{NAV.map(([id, label, Icon]) => (
          <li key={id}><button className={page === id ? "on" : ""} aria-current={page === id ? "page" : undefined} onClick={() => setPage(id)}><Icon size={17} strokeWidth={1.75} />{label}</button></li>
        ))}</ul>
        <div className="nav-foot">
          {game && <p><i className="live" />{game.game.name}</p>}
          <p className="muted">{session ? `Perfil ${PROFILE[session.profile]} activo` : "Sin perfil activo"}</p>
        </div>
      </nav>
      <main key={page}><Current go={setPage} /></main>
    </div>
  );
}
