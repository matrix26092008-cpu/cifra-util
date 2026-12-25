//! Monitores: modos admitidos, frecuencia, tipo de conexión y EDID.
use super::sys::{adapters, hklm};
use super::{from_wide, luid_str, pw, wide};
use crate::change::Val;
use crate::edid;
use crate::model::*;
use windows::core::Interface;
use windows::Win32::Devices::Display::*;
use windows::Win32::Graphics::Dxgi::*;
use windows::Win32::Graphics::Gdi::*;

fn devmode() -> DEVMODEW {
    DEVMODEW { dmSize: size_of::<DEVMODEW>() as u16, ..Default::default() }
}

fn mode_of(d: &DEVMODEW) -> Mode {
    Mode { w: d.dmPelsWidth, h: d.dmPelsHeight, hz: d.dmDisplayFrequency }
}

pub fn current(device: &str) -> Option<Mode> {
    let (d, mut m) = (wide(device), devmode());
    unsafe { EnumDisplaySettingsExW(pw(&d), ENUM_CURRENT_SETTINGS, &mut m, Default::default()) }.as_bool().then(|| mode_of(&m)).filter(|m| m.w > 0)
}

/// Sin EDS_RAWMODE, Windows solo enumera los modos que admiten a la vez monitor, GPU y conexión.
fn modes(device: &str) -> Vec<Mode> {
    let d = wide(device);
    let mut v = vec![];
    for i in 0.. {
        let mut m = devmode();
        if !unsafe { EnumDisplaySettingsExW(pw(&d), ENUM_DISPLAY_SETTINGS_MODE(i), &mut m, Default::default()) }.as_bool() {
            break;
        }
        // 0 y 1 significan "frecuencia predeterminada"; se descartan los modos entrelazados.
        let interlaced = unsafe { m.Anonymous2.dmDisplayFlags } & 2 != 0;
        if m.dmBitsPerPel == 32 && m.dmDisplayFrequency > 1 && !interlaced {
            v.push(mode_of(&m));
        }
    }
    v.sort_by(|a, b| b.cmp(a));
    v.dedup();
    v
}

/// `None` vuelve al modo guardado. Con `persist` se guarda en el registro de Windows.
pub fn set(device: &str, mode: Option<Mode>, persist: bool) -> R<()> {
    let d = wide(device);
    let explain = |r: DISP_CHANGE| match r {
        DISP_CHANGE_SUCCESSFUL => Ok(()),
        DISP_CHANGE_BADMODE => Err("El monitor o la GPU no admiten ese modo".into()),
        DISP_CHANGE_RESTART => Err("Windows exige reiniciar para usar ese modo".into()),
        r => Err(format!("Windows rechazó el cambio de modo (código {})", r.0)),
    };
    let Some(want) = mode else {
        return explain(unsafe { ChangeDisplaySettingsExW(pw(&d), None, None, CDS_TYPE(0), None) });
    };
    if current(device) != Some(want) && !modes(device).contains(&want) {
        return Err(format!("{}×{} a {} Hz no está entre los modos admitidos", want.w, want.h, want.hz));
    }
    let mut m = devmode();
    unsafe {
        if !EnumDisplaySettingsExW(pw(&d), ENUM_CURRENT_SETTINGS, &mut m, Default::default()).as_bool() {
            return Err("Monitor no conectado".into());
        }
        (m.dmPelsWidth, m.dmPelsHeight, m.dmDisplayFrequency) = (want.w, want.h, want.hz);
        m.dmFields = DM_PELSWIDTH | DM_PELSHEIGHT | DM_DISPLAYFREQUENCY;
        explain(ChangeDisplaySettingsExW(pw(&d), Some(&m), None, CDS_TEST, None))?;
        explain(ChangeDisplaySettingsExW(pw(&d), Some(&m), None, if persist { CDS_UPDATEREGISTRY } else { CDS_TYPE(0) }, None))
    }
}

struct Path {
    gdi: String,
    name: String,
    connection: &'static str,
    hz: Option<f64>,
    gpu_id: String,
    device_path: String,
}

fn connection(t: DISPLAYCONFIG_VIDEO_OUTPUT_TECHNOLOGY) -> &'static str {
    match t.0 {
        0 => "VGA",
        4 => "DVI",
        5 => "HDMI",
        6 | 11 => "Panel integrado",
        10 => "DisplayPort",
        15 => "Miracast",
        16 | 17 => "Pantalla indirecta o virtual",
        18 => "DisplayPort por USB4/Thunderbolt",
        i32::MIN => "Panel integrado",
        _ => "Desconocida",
    }
}

fn paths() -> Vec<Path> {
    unsafe {
        let (mut np, mut nm) = (0, 0);
        if GetDisplayConfigBufferSizes(QDC_ONLY_ACTIVE_PATHS, &mut np, &mut nm).0 != 0 {
            return vec![];
        }
        let mut ps = vec![DISPLAYCONFIG_PATH_INFO::default(); np as usize];
        let mut ms = vec![DISPLAYCONFIG_MODE_INFO::default(); nm as usize];
        if QueryDisplayConfig(QDC_ONLY_ACTIVE_PATHS, &mut np, ps.as_mut_ptr(), &mut nm, ms.as_mut_ptr(), None).0 != 0 {
            return vec![];
        }
        ps.truncate(np as usize);
        ps.iter()
            .map(|p| {
                let mut s = DISPLAYCONFIG_SOURCE_DEVICE_NAME::default();
                s.header = DISPLAYCONFIG_DEVICE_INFO_HEADER {
                    r#type: DISPLAYCONFIG_DEVICE_INFO_GET_SOURCE_NAME,
                    size: size_of::<DISPLAYCONFIG_SOURCE_DEVICE_NAME>() as u32,
                    adapterId: p.sourceInfo.adapterId,
                    id: p.sourceInfo.id,
                };
                DisplayConfigGetDeviceInfo(&mut s.header);
                let mut t = DISPLAYCONFIG_TARGET_DEVICE_NAME::default();
                t.header = DISPLAYCONFIG_DEVICE_INFO_HEADER {
                    r#type: DISPLAYCONFIG_DEVICE_INFO_GET_TARGET_NAME,
                    size: size_of::<DISPLAYCONFIG_TARGET_DEVICE_NAME>() as u32,
                    adapterId: p.targetInfo.adapterId,
                    id: p.targetInfo.id,
                };
                DisplayConfigGetDeviceInfo(&mut t.header);
                let r = p.targetInfo.refreshRate;
                Path {
                    gdi: from_wide(&s.viewGdiDeviceName),
                    name: from_wide(&t.monitorFriendlyDeviceName),
                    connection: connection(p.targetInfo.outputTechnology),
                    hz: (r.Denominator > 0 && r.Numerator > 0).then(|| r.Numerator as f64 / r.Denominator as f64),
                    gpu_id: luid_str(p.sourceInfo.adapterId.HighPart, p.sourceInfo.adapterId.LowPart),
                    device_path: from_wide(&t.monitorDevicePath),
                }
            })
            .collect()
    }
}

/// `\\?\DISPLAY#GSM5B09#5&1234#{guid}` -> EDID guardado por Windows para ese monitor.
fn read_edid(path: &str) -> Option<edid::EdidInfo> {
    let mut it = path.trim_start_matches(r"\\?\").split('#');
    let (bus, model, inst) = (it.next()?, it.next()?, it.next()?);
    let k = hklm(&format!(r"SYSTEM\CurrentControlSet\Enum\{bus}\{model}\{inst}\Device Parameters"))?;
    edid::parse(&k.get_raw_value("EDID").ok()?.bytes)
}

fn tearing() -> Option<bool> {
    unsafe {
        let f: IDXGIFactory5 = CreateDXGIFactory1::<IDXGIFactory1>().ok()?.cast().ok()?;
        let mut v = 0i32;
        f.CheckFeatureSupport(DXGI_FEATURE_PRESENT_ALLOW_TEARING, &mut v as *mut _ as *mut _, 4).ok()?;
        Some(v != 0)
    }
}

pub fn list() -> Displays {
    let (paths, gpus) = (paths(), adapters());
    let mut items = vec![];
    for i in 0.. {
        let mut d = DISPLAY_DEVICEW { cb: size_of::<DISPLAY_DEVICEW>() as u32, ..Default::default() };
        if !unsafe { EnumDisplayDevicesW(None, i, &mut d, 0) }.as_bool() {
            break;
        }
        if (d.StateFlags & DISPLAY_DEVICE_ATTACHED_TO_DESKTOP).0 == 0 {
            continue;
        }
        let device = from_wide(&d.DeviceName);
        let Some(cur) = current(&device) else { continue };
        let modes = modes(&device);
        let p = paths.iter().find(|p| p.gdi == device);
        items.push(Display {
            name: p.map(|p| p.name.clone()).filter(|n| !n.is_empty()).unwrap_or_else(|| format!("Pantalla {}", items.len() + 1)),
            primary: (d.StateFlags & DISPLAY_DEVICE_PRIMARY_DEVICE).0 != 0,
            gpu: p
                .and_then(|p| gpus.iter().find(|g| luid_str(g.AdapterLuid.HighPart, g.AdapterLuid.LowPart) == p.gpu_id))
                .map(|g| from_wide(&g.Description))
                .unwrap_or_else(|| from_wide(&d.DeviceString)),
            gpu_id: p.map(|p| p.gpu_id.clone()).unwrap_or_default(),
            connection: p.map_or("Desconocida", |p| p.connection).into(),
            exact_hz: p.and_then(|p| p.hz),
            max_hz: modes.iter().map(|m| m.hz).max().unwrap_or(cur.hz),
            max_hz_current_res: modes.iter().filter(|m| (m.w, m.h) == (cur.w, cur.h)).map(|m| m.hz).max().unwrap_or(cur.hz),
            edid: p.and_then(|p| read_edid(&p.device_path)),
            current: cur,
            modes,
            device,
        });
    }
    let windows_vrr = match super::write::read(&crate::change::Target::DxUser { key: "VRROptimizeEnable".into() }) {
        Ok(Val::Str(s)) => Some(s == "1"),
        Ok(_) => Some(false),
        Err(_) => None,
    };
    Displays { items, windows_vrr, tearing_support: tearing() }
}
