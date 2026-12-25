pub mod catalog;
pub mod change;
pub mod core;
pub mod db;
pub mod edid;
pub mod engine;
pub mod findings;
pub mod games;
pub mod model;
pub mod nettest;
pub mod overclock;
pub mod platform;
pub mod procs;
pub mod smbios;
pub mod stats;

use crate::core::Core;
use platform::Platform;
use serde_json::Value;
use std::sync::atomic::Ordering;
use std::sync::Arc;
use tauri::{Emitter, Manager, RunEvent, State, WindowEvent};

/// Única puerta de entrada desde la interfaz. `Core::dispatch` valida método y parámetros.
#[tauri::command]
async fn api(core: State<'_, Arc<Core>>, method: String, args: Option<Value>) -> Result<Value, String> {
    let c = core.inner().clone();
    tauri::async_runtime::spawn_blocking(move || c.dispatch(&method, args.unwrap_or(Value::Null))).await.map_err(|e| e.to_string())?
}

#[tauri::command]
fn restart_as_admin(app: tauri::AppHandle, core: State<'_, Arc<Core>>) -> Result<(), String> {
    // La nueva instancia debe poder arrancar mientras esta se cierra.
    tauri_plugin_single_instance::destroy(&app);
    core.plat.restart_as_admin()?;
    app.exit(0);
    Ok(())
}

pub fn run() {
    let app = tauri::Builder::default()
        .plugin(tauri_plugin_single_instance::init(|app, _, _| {
            if let Some(w) = app.get_webview_window("main") {
                let _ = w.unminimize();
                let _ = w.set_focus();
            }
        }))
        .setup(|app| {
            let h = app.handle().clone();
            let dir = app.path().app_local_data_dir()?;
            let core = Core::new(Some(dir), Box::new(move |e, v| {
                let _ = h.emit(e, v);
            }))?;
            core.spawn();
            app.manage(core);
            Ok(())
        })
        .on_window_event(|w, e| {
            if let (WindowEvent::Resized(_) | WindowEvent::Focused(_), Some(c)) = (e, w.try_state::<Arc<Core>>()) {
                c.hidden.store(w.is_minimized().unwrap_or(false), Ordering::Relaxed);
            }
        })
        .invoke_handler(tauri::generate_handler![api, restart_as_admin])
        .build(tauri::generate_context!())
        .expect("no se pudo iniciar NEXUS BOOST");
    app.run(|app, e| {
        if let RunEvent::Exit = e {
            if let Some(c) = app.try_state::<Arc<Core>>() {
                c.shutdown();
            }
        }
    });
}
