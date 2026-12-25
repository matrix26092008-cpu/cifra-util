//! FPS reales mediante ETW: cuenta las llamadas Present que publican los proveedores
//! documentados de DXGI (DX10/11/12) y Direct3D 9. No inyecta nada en el juego,
//! por lo que no interfiere con los sistemas antitrampas. Requiere administrador.
use super::wide;
use crate::model::*;
use crate::platform::FpsMeter;
use crate::stats;
use std::collections::{HashMap, VecDeque};
use std::ffi::c_void;
use std::sync::{Arc, Mutex};
use windows::core::{GUID, PCWSTR, PWSTR};
use windows::Win32::Foundation::{ERROR_ACCESS_DENIED, ERROR_SUCCESS};
use windows::Win32::System::Diagnostics::Etw::*;
use windows::Win32::System::Performance::{QueryPerformanceCounter, QueryPerformanceFrequency};

const DXGI: GUID = GUID::from_u128(0xCA11C036_0102_4A2D_A6AD_F03CFED5D3C9);
const D3D9: GUID = GUID::from_u128(0x783ACA0A_790E_4D7F_8451_AA850511C6B9);
const DXGI_PRESENT_START: u16 = 42;
const DXGI_PRESENT_MPO_START: u16 = 55;
const D3D9_PRESENT_START: u16 = 1;
const PRESENT_TEST: u32 = 1;
const SESSION: &str = "NexusBoostFps";

type Frames = Arc<Mutex<HashMap<u32, VecDeque<i64>>>>;

pub struct Etw {
    session: CONTROLTRACE_HANDLE,
    consumer: PROCESSTRACE_HANDLE,
    thread: Option<std::thread::JoinHandle<()>>,
    frames: Frames,
    freq: i64,
}

#[repr(C)]
struct Props {
    p: EVENT_TRACE_PROPERTIES,
    name: [u16; 64],
}

fn props() -> Props {
    let mut p = Props { p: Default::default(), name: [0; 64] };
    p.p.Wnode.BufferSize = size_of::<Props>() as u32;
    p.p.Wnode.Flags = WNODE_FLAG_TRACED_GUID;
    p.p.Wnode.ClientContext = 1; // Marcas de tiempo con QueryPerformanceCounter.
    p.p.LogFileMode = EVENT_TRACE_REAL_TIME_MODE;
    p.p.FlushTimer = 1;
    p.p.LoggerNameOffset = std::mem::offset_of!(Props, name) as u32;
    p
}

unsafe extern "system" fn on_event(r: *mut EVENT_RECORD) {
    let r = &*r;
    let h = &r.EventHeader;
    let present = match h.ProviderId {
        DXGI => matches!(h.EventDescriptor.Id, DXGI_PRESENT_START | DXGI_PRESENT_MPO_START),
        D3D9 => h.EventDescriptor.Id == D3D9_PRESENT_START,
        _ => false,
    };
    if !present || r.UserContext.is_null() {
        return;
    }
    // Carga útil: puntero al swap chain y, a continuación, los flags de Present.
    let ptr = if h.Flags & EVENT_HEADER_FLAG_32_BIT_HEADER as u16 != 0 { 4 } else { 8 };
    if h.ProviderId == DXGI && r.UserDataLength as usize >= ptr + 4 {
        let flags = r.UserData.cast::<u8>().add(ptr).cast::<u32>().read_unaligned();
        if flags & PRESENT_TEST != 0 {
            return; // Comprobación de visibilidad: no dibuja ningún fotograma.
        }
    }
    let frames = &*(r.UserContext as *const Mutex<HashMap<u32, VecDeque<i64>>>);
    if let Ok(mut f) = frames.lock() {
        let q = f.entry(h.ProcessId).or_default();
        q.push_back(h.TimeStamp);
        while q.len() > 20_000 {
            q.pop_front();
        }
    };
}

impl Etw {
    pub fn start() -> R<Etw> {
        unsafe {
            let name = wide(SESSION);
            // Una sesión huérfana de un cierre inesperado impediría abrir otra.
            let mut old = props();
            let _ = ControlTraceW(CONTROLTRACE_HANDLE::default(), PCWSTR(name.as_ptr()), &mut old.p, EVENT_TRACE_CONTROL_STOP);
            let mut p = props();
            let mut session = CONTROLTRACE_HANDLE::default();
            match StartTraceW(&mut session, PCWSTR(name.as_ptr()), &mut p.p) {
                ERROR_SUCCESS => {}
                ERROR_ACCESS_DENIED => return Err("Medir FPS requiere permisos de administrador".into()),
                e => return Err(format!("No se pudo iniciar la sesión ETW (error {})", e.0)),
            }
            let mut me = Etw { session, consumer: PROCESSTRACE_HANDLE { Value: u64::MAX }, thread: None, frames: Default::default(), freq: 1 };
            for g in [DXGI, D3D9] {
                let e = EnableTraceEx2(session, &g, EVENT_CONTROL_CODE_ENABLE_PROVIDER.0, TRACE_LEVEL_INFORMATION as u8, 0, 0, 0, None);
                if e != ERROR_SUCCESS {
                    return Err(format!("No se pudo activar el proveedor de fotogramas (error {})", e.0));
                }
            }
            let _ = QueryPerformanceFrequency(&mut me.freq);
            let mut n2 = wide(SESSION);
            let mut log = EVENT_TRACE_LOGFILEW { LoggerName: PWSTR(n2.as_mut_ptr()), ..Default::default() };
            log.Anonymous1.ProcessTraceMode = PROCESS_TRACE_MODE_REAL_TIME | PROCESS_TRACE_MODE_EVENT_RECORD | PROCESS_TRACE_MODE_RAW_TIMESTAMP;
            log.Anonymous2.EventRecordCallback = Some(on_event);
            log.Context = Arc::as_ptr(&me.frames) as *mut c_void;
            me.consumer = OpenTraceW(&mut log);
            if me.consumer.Value == u64::MAX {
                return Err("No se pudo leer la sesión ETW".into());
            }
            // El hilo conserva su propia referencia: el contexto vive mientras haya callbacks.
            let (c, keep) = (me.consumer, me.frames.clone());
            me.thread = Some(std::thread::spawn(move || {
                let _ = ProcessTrace(&[c], None, None);
                drop(keep);
            }));
            Ok(me)
        }
    }
}

impl Drop for Etw {
    fn drop(&mut self) {
        unsafe {
            let mut p = props();
            let _ = ControlTraceW(self.session, PCWSTR::null(), &mut p.p, EVENT_TRACE_CONTROL_STOP);
            if self.consumer.Value != u64::MAX {
                let _ = CloseTrace(self.consumer);
            }
        }
        if let Some(t) = self.thread.take() {
            let _ = t.join();
        }
    }
}

impl FpsMeter for Etw {
    fn read(&self, pid: u32) -> Option<Fps> {
        let mut now = 0;
        unsafe { QueryPerformanceCounter(&mut now) }.ok()?;
        let mut f = self.frames.lock().ok()?;
        // Ventana de 10 s para el 1 % low; los procesos sin actividad se olvidan.
        f.retain(|_, q| {
            while q.front().is_some_and(|t| now - t > 10 * self.freq) {
                q.pop_front();
            }
            !q.is_empty()
        });
        let q = f.get(&pid)?;
        let ms: Vec<f64> = q.iter().zip(q.iter().skip(1)).map(|(a, b)| (b - a) as f64 * 1000.0 / self.freq as f64).filter(|d| *d >= 0.0).collect();
        // ETW entrega con hasta 1 s de retraso: los últimos 2 s se miden desde el último evento.
        let last = *q.back()?;
        if now - last > 3 * self.freq {
            return None;
        }
        let recent: Vec<f64> = q.iter().zip(q.iter().skip(1)).filter(|(a, _)| last - **a <= 2 * self.freq).map(|(a, b)| (b - a) as f64 * 1000.0 / self.freq as f64).collect();
        let avg = stats::mean(&recent).filter(|m| *m > 0.0)?;
        Some(Fps { pid, process: String::new(), fps: 1000.0 / avg, low1: stats::low1(&ms), frame_ms: avg })
    }
}
