#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

fn main() {
    // Proceso auxiliar elevado: aplica un lote validado y termina, sin abrir ventana.
    #[cfg(windows)]
    {
        let mut a = std::env::args().skip(1);
        if a.next().as_deref() == Some("--nexus-elevated") {
            let code = a.next().map_or(2, |p| nexus_boost_lib::platform::windows::run_elevated_payload(&p));
            std::process::exit(code);
        }
    }
    nexus_boost_lib::run();
}
