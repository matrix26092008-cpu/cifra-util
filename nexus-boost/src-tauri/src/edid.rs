//! Lectura del EDID del monitor: rango vertical y señales de refresco variable.
use serde::{Deserialize, Serialize};

#[derive(Clone, Debug, Default, PartialEq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct EdidInfo {
    pub range_hz: Option<(u32, u32)>,
    /// Bloque de fabricante AMD (FreeSync sobre HDMI o declarado explícitamente).
    pub freesync: Option<(u32, u32)>,
    /// VRR de HDMI 2.1 (HDMI Forum VSDB).
    pub hdmi_vrr: Option<(u32, u32)>,
    pub continuous: bool,
}

pub fn parse(e: &[u8]) -> Option<EdidInfo> {
    if e.len() < 128 || e[..8] != [0, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0xFF, 0] {
        return None;
    }
    let mut out = EdidInfo { continuous: e[24] & 1 != 0, ..Default::default() };
    for d in [54, 72, 90, 108] {
        let b = &e[d..d + 18];
        if b[..3] == [0, 0, 0] && b[3] == 0xFD {
            let hi = if b[4] & 0b10 != 0 { 255 } else { 0 };
            let lo = if b[4] & 0b11 == 0b11 { 255 } else { 0 };
            out.range_hz = Some((b[5] as u32 + lo, b[6] as u32 + hi));
        }
    }
    for ext in e[128..].chunks_exact(128) {
        if ext[0] != 0x02 {
            continue;
        }
        let end = (ext[2] as usize).min(127);
        let mut p = 4;
        while p < end {
            let (tag, len) = (ext[p] >> 5, (ext[p] & 0x1F) as usize);
            let Some(b) = ext.get(p + 1..p + 1 + len) else { break };
            if tag == 3 && len >= 3 {
                let x = &b[3..];
                match b[..3] {
                    [0x1A, 0, 0] if x.len() >= 4 && x[3] > x[2] => out.freesync = Some((x[2] as u32, x[3] as u32)),
                    [0xD8, 0x5D, 0xC4] if x.len() >= 7 => {
                        let min = (x[5] & 0x3F) as u32;
                        if min > 0 {
                            out.hdmi_vrr = Some((min, ((x[5] as u32 & 0xC0) << 2) | x[6] as u32));
                        }
                    }
                    _ => {}
                }
            }
            p += 1 + len;
        }
    }
    Some(out)
}

#[cfg(test)]
mod tests {
    use super::*;
    fn base() -> Vec<u8> {
        let mut e = vec![0u8; 256];
        e[1..7].fill(0xFF);
        e[72..81].copy_from_slice(&[0, 0, 0, 0xFD, 0b10, 48, 25, 0, 0]);
        e[128] = 2;
        e
    }
    #[test]
    fn rango_con_desplazamiento_y_freesync() {
        let mut e = base();
        e[130] = 4 + 9 + 11;
        e[132..141].copy_from_slice(&[(3 << 5) | 8, 0x1A, 0, 0, 1, 1, 48, 144, 0]);
        e[141..152].copy_from_slice(&[(3 << 5) | 10, 0xD8, 0x5D, 0xC4, 1, 0, 0, 0, 0, 48, 120]);
        let i = parse(&e).unwrap();
        assert_eq!(i.range_hz, Some((48, 280)));
        assert_eq!(i.freesync, Some((48, 144)));
        assert_eq!(i.hdmi_vrr, Some((48, 120)));
    }
    #[test]
    fn invalido_o_truncado() {
        assert!(parse(&[0; 128]).is_none());
        assert!(parse(&[1, 2]).is_none());
        let mut e = base();
        e[130] = 127;
        e[132..].fill(0xFF);
        assert!(parse(&e).is_some());
    }
}
