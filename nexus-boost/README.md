# NEXUS BOOST

Aplicación de escritorio para Windows 10 y 11 (x64) que mide el equipo, propone ajustes gaming compatibles y los aplica de forma reversible. Tauri 2, React, TypeScript, Rust y SQLite.

## Desarrollo

```bash
npm install
npm run tauri dev      # requiere Rust y, en Windows, las Build Tools de Visual Studio
npm run tauri build    # genera el instalador en src-tauri/target/release/bundle/nsis
npm test
cargo test --manifest-path src-tauri/Cargo.toml --lib
```

En Linux arranca en modo de solo lectura: monitoriza, pero no optimiza.

`src-tauri/tests/windows_system.rs` **modifica el sistema** (energía, registro, DNS) y lo restaura. Solo se ejecuta con `NEXUS_SYSTEM_TESTS=1`; está pensado para la máquina desechable de GitHub Actions, no para tu PC.

## Arquitectura

| Archivo (`src-tauri/src`) | Función |
|---|---|
| `core.rs` | Estado, bucles de fondo y API única para la interfaz (`dispatch`) |
| `engine.rs` | Aplica, verifica, deshace y recupera cambios. Independiente de la plataforma |
| `change.rs` | Tipos de cambio y **lista blanca**: lo que no está ahí no se puede escribir |
| `catalog.rs` | Optimizaciones: compatibilidad, motivo y cambios exactos. Función pura |
| `findings.rs`, `overclock.rs` | Diagnóstico y compatibilidad con overclock |
| `platform/mod.rs` | Trait que hay que implementar para otro sistema operativo |
| `platform/windows/` | APIs nativas: PDH, D3DKMT, NVML, WLAN, IP Helper, ETW, Power, GDI |

### Garantías de cada cambio

1. Se valida contra la lista blanca.
2. El valor original se guarda en SQLite antes de escribir.
3. Se escribe y se vuelve a leer. Si no coincide, se deshace.
4. Si la aplicación se cierra a medias, el siguiente arranque lo resuelve.

La aplicación se ejecuta sin privilegios. Un cambio de máquina lanza un proceso auxiliar con UAC que vuelve a validar el lote, escribe y termina.

## Origen de los datos

| Dato | Fuente | Limitación |
|---|---|---|
| Uso y frecuencia de CPU | PDH | |
| Temperatura de CPU | LibreHardwareMonitor (servidor web, puerto 8085) o zona ACPI | Windows no ofrece una API para el sensor exacto. ACPI es orientativa |
| Consumo de CPU | LibreHardwareMonitor o Energy Meter | No existe en todos los equipos |
| GPU | PDH y D3DKMT; NVML en NVIDIA | Vatios y motivo de limitación, solo en NVIDIA |
| FPS | ETW (DXGI y D3D9) | Requiere administrador. No cubre Vulkan/OpenGL sin DXGI |
| Ping | ICMP, o TCP 443 si la red bloquea ICMP | |
| Velocidad | speed.cloudflare.com | Solo cuando el usuario la inicia |
| Monitor | EnumDisplaySettings, QueryDisplayConfig, EDID | El estado de G-SYNC/FreeSync solo lo da el software del fabricante |

Un dato que no se puede leer aparece como no disponible; nunca se estima.

## Lo que no hace a propósito

No aplica overclock ni voltajes, no toca protecciones térmicas, firewall, IPv6 ni parámetros TCP, no vacía la RAM y ningún perfil cierra aplicaciones.
