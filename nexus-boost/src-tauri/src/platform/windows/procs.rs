//! Procesos: listado, cierre ordenado y EcoQoS (Efficiency Mode) reversible.
use super::from_wide;
use crate::model::*;
use crate::platform::EcoState;
use crate::procs::protection;
use std::collections::HashSet;
use std::ffi::c_void;
use windows::core::{BOOL, PWSTR};
use windows::Win32::Foundation::*;
use windows::Win32::System::Diagnostics::ToolHelp::*;
use windows::Win32::System::ProcessStatus::*;
use windows::Win32::System::RemoteDesktop::ProcessIdToSessionId;
use windows::Win32::System::Threading::*;
use windows::Win32::UI::WindowsAndMessaging::*;

struct Handle(HANDLE);
impl Drop for Handle {
    fn drop(&mut self) {
        unsafe {
            let _ = CloseHandle(self.0);
        }
    }
}

fn open(pid: u32, access: PROCESS_ACCESS_RIGHTS) -> windows::core::Result<Handle> {
    unsafe { OpenProcess(access, false, pid) }.map(Handle)
}

fn ft(f: FILETIME) -> u64 {
    (f.dwHighDateTime as u64) << 32 | f.dwLowDateTime as u64
}

/// (inicio, tiempo de CPU) en unidades de 100 ns.
fn times(h: &Handle) -> Option<(u64, u64)> {
    let mut t = [FILETIME::default(); 4];
    let [c, e, k, u] = &mut t;
    unsafe { GetProcessTimes(h.0, c, e, k, u) }.ok()?;
    Some((ft(t[0]), ft(t[2]) + ft(t[3])))
}

unsafe extern "system" fn collect(h: HWND, l: LPARAM) -> BOOL {
    if IsWindowVisible(h).as_bool() && GetWindowTextLengthW(h) > 0 {
        let mut pid = 0;
        GetWindowThreadProcessId(h, Some(&mut pid));
        (*(l.0 as *mut Vec<(u32, isize)>)).push((pid, h.0 as isize));
    }
    true.into()
}

fn windows_by_pid() -> Vec<(u32, isize)> {
    let mut v: Vec<(u32, isize)> = vec![];
    unsafe {
        let _ = EnumWindows(Some(collect), LPARAM(&mut v as *mut _ as isize));
    }
    v
}

pub fn list() -> Vec<Process> {
    let mut out = vec![];
    let with_window: HashSet<u32> = windows_by_pid().into_iter().map(|w| w.0).collect();
    let windir = std::env::var("SystemRoot").unwrap_or_else(|_| r"C:\Windows".into());
    unsafe {
        let Ok(s) = CreateToolhelp32Snapshot(TH32CS_SNAPPROCESS, 0).map(Handle) else { return out };
        let mut e = PROCESSENTRY32W { dwSize: size_of::<PROCESSENTRY32W>() as u32, ..Default::default() };
        let mut ok = Process32FirstW(s.0, &mut e).is_ok();
        while ok {
            if e.th32ProcessID != 0 {
                let mut p = Process {
                    pid: e.th32ProcessID,
                    parent: e.th32ParentProcessID,
                    name: from_wide(&e.szExeFile),
                    has_window: with_window.contains(&e.th32ProcessID),
                    ..Default::default()
                };
                let mut ses = 0;
                p.session0 = ProcessIdToSessionId(p.pid, &mut ses).is_ok() && ses == 0;
                if let Ok(h) = open(p.pid, PROCESS_QUERY_LIMITED_INFORMATION) {
                    let mut b = [0u16; 1024];
                    let mut n = b.len() as u32;
                    if QueryFullProcessImageNameW(h.0, PROCESS_NAME_WIN32, PWSTR(b.as_mut_ptr()), &mut n).is_ok() {
                        p.path = Some(from_wide(&b));
                    }
                    let mut m = PROCESS_MEMORY_COUNTERS::default();
                    if GetProcessMemoryInfo(h.0, &mut m, size_of::<PROCESS_MEMORY_COUNTERS>() as u32).is_ok() {
                        p.mem = m.WorkingSetSize as u64;
                    }
                    if let Some((s, c)) = times(&h) {
                        (p.started, p.cpu_time) = (s, c);
                    }
                    let mut c = BOOL(0);
                    p.critical = IsProcessCritical(h.0, &mut c).is_ok() && c.as_bool();
                }
                p.protected = protection(&p, std::process::id(), &windir);
                out.push(p);
            }
            ok = Process32NextW(s.0, &mut e).is_ok();
        }
    }
    out
}

/// Comprueba que el PID sigue siendo el mismo proceso que vio el usuario.
fn same(h: &Handle, started: u64) -> bool {
    times(h).is_some_and(|(s, _)| s == started)
}

pub fn close(pid: u32, started: u64, force: bool) -> R<()> {
    let access = PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_SYNCHRONIZE | if force { PROCESS_TERMINATE } else { Default::default() };
    let h = open(pid, access).map_err(|e| format!("No se puede acceder al proceso: {}", e.message()))?;
    if !same(&h, started) {
        return Err("El proceso ya no existe".into());
    }
    unsafe {
        if force {
            return TerminateProcess(h.0, 1).map_err(|e| e.message());
        }
        let wins: Vec<_> = windows_by_pid().into_iter().filter(|w| w.0 == pid).collect();
        if wins.is_empty() {
            return Err("La aplicación no tiene ventana que cerrar; usa «Forzar cierre»".into());
        }
        for (_, w) in wins {
            let _ = PostMessageW(Some(HWND(w as *mut c_void)), WM_CLOSE, WPARAM(0), LPARAM(0));
        }
        if WaitForSingleObject(h.0, 4000) == WAIT_OBJECT_0 {
            Ok(())
        } else {
            Err("La aplicación sigue abierta: puede estar pidiendo guardar cambios o quedarse en la bandeja".into())
        }
    }
}

fn throttling(h: &Handle, set: Option<PROCESS_POWER_THROTTLING_STATE>) -> Option<PROCESS_POWER_THROTTLING_STATE> {
    let n = size_of::<PROCESS_POWER_THROTTLING_STATE>() as u32;
    unsafe {
        match set {
            Some(s) => SetProcessInformation(h.0, ProcessPowerThrottling, &s as *const _ as *const c_void, n).ok().map(|_| s),
            None => {
                let mut s = PROCESS_POWER_THROTTLING_STATE { Version: PROCESS_POWER_THROTTLING_CURRENT_VERSION, ..Default::default() };
                // Windows 10 no permite leer el estado: se asume el predeterminado (lo decide el sistema).
                let _ = GetProcessInformation(h.0, ProcessPowerThrottling, &mut s as *mut _ as *mut c_void, n);
                Some(s)
            }
        }
    }
}

pub fn eco_on(p: &Process) -> Option<EcoState> {
    let h = open(p.pid, PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_SET_INFORMATION).ok()?;
    if !same(&h, p.started) {
        return None;
    }
    let old = throttling(&h, None)?;
    if old.StateMask & PROCESS_POWER_THROTTLING_EXECUTION_SPEED != 0 {
        return None; // Ya estaba en modo eficiencia.
    }
    throttling(
        &h,
        Some(PROCESS_POWER_THROTTLING_STATE {
            Version: PROCESS_POWER_THROTTLING_CURRENT_VERSION,
            ControlMask: old.ControlMask | PROCESS_POWER_THROTTLING_EXECUTION_SPEED,
            StateMask: old.StateMask | PROCESS_POWER_THROTTLING_EXECUTION_SPEED,
        }),
    )?;
    Some(EcoState { pid: p.pid, started: p.started, control: old.ControlMask, state: old.StateMask })
}

pub fn eco_restore(s: &EcoState) {
    if let Ok(h) = open(s.pid, PROCESS_QUERY_LIMITED_INFORMATION | PROCESS_SET_INFORMATION) {
        if same(&h, s.started) {
            throttling(&h, Some(PROCESS_POWER_THROTTLING_STATE { Version: PROCESS_POWER_THROTTLING_CURRENT_VERSION, ControlMask: s.control, StateMask: s.state }));
        }
    }
}
