//! Parser de la tabla SMBIOS (especificación DMTF DSP0134): RAM, placa y chasis.
use crate::model::RamModule;

#[derive(Debug, Default)]
pub struct Smbios {
    pub modules: Vec<RamModule>,
    pub slots: u32,
    pub board: String,
    pub is_laptop: bool,
}

fn u16_at(s: &[u8], o: usize) -> Option<u16> {
    Some(u16::from_le_bytes(s.get(o..o + 2)?.try_into().ok()?))
}

fn string(strings: &[u8], idx: Option<&u8>) -> Option<String> {
    let i = *idx? as usize;
    if i == 0 {
        return None;
    }
    let s = String::from_utf8_lossy(strings.split(|b| *b == 0).nth(i - 1)?).trim().to_string();
    let junk = ["", "unknown", "undefined", "not specified", "to be filled by o.e.m.", "none"];
    (!junk.contains(&s.to_lowercase().as_str())).then_some(s)
}

fn kind(code: u8) -> Option<&'static str> {
    Some(match code {
        0x13 => "DDR2",
        0x18 => "DDR3",
        0x1A => "DDR4",
        0x1D => "LPDDR3",
        0x1E => "LPDDR4",
        0x20 | 0x21 => "HBM",
        0x22 => "DDR5",
        0x23 => "LPDDR5",
        _ => return None,
    })
}

/// `table`: estructuras SMBIOS sin la cabecera de 8 bytes de `RawSMBIOSData`.
pub fn parse(table: &[u8]) -> Smbios {
    let mut out = Smbios::default();
    let mut p = 0;
    while p + 4 <= table.len() {
        let (ty, len) = (table[p], table[p + 1] as usize);
        if len < 4 || p + len > table.len() {
            break;
        }
        let s = &table[p..p + len];
        let rest = &table[p + len..];
        // El bloque de cadenas termina en doble cero.
        let end = rest.windows(2).position(|w| w == [0, 0]).map(|i| i + 2).unwrap_or(rest.len());
        let strings = &rest[..end];
        match ty {
            2 if out.board.is_empty() => {
                out.board = [string(strings, s.get(4)), string(strings, s.get(5))]
                    .into_iter()
                    .flatten()
                    .collect::<Vec<_>>()
                    .join(" ");
            }
            3 => {
                if let Some(c) = s.get(5) {
                    out.is_laptop |= matches!(c & 0x7f, 8 | 9 | 10 | 14 | 30 | 31 | 32);
                }
            }
            17 => {
                out.slots += 1;
                let size = match u16_at(s, 0x0C) {
                    Some(0x7FFF) => s.get(0x1C..0x20).map(|b| u32::from_le_bytes(b.try_into().unwrap()) as u64 & 0x7FFF_FFFF),
                    Some(0xFFFF) | None => None,
                    Some(v) if v & 0x8000 != 0 => Some((v & 0x7FFF) as u64 / 1024),
                    Some(v) => Some(v as u64),
                };
                if let Some(size_mb) = size.filter(|v| *v > 0) {
                    let speed = |o| u16_at(s, o).filter(|v| *v != 0 && *v != 0xFFFF).map(u32::from);
                    out.modules.push(RamModule {
                        slot: string(strings, s.get(0x10)).unwrap_or_else(|| format!("Ranura {}", out.slots)),
                        size_mb,
                        kind: s.get(0x12).and_then(|k| kind(*k)).map(String::from),
                        rated_mts: speed(0x15),
                        configured_mts: speed(0x20),
                        manufacturer: string(strings, s.get(0x17)),
                        part: string(strings, s.get(0x1A)),
                    });
                }
            }
            127 => break,
            _ => {}
        }
        p += len + end;
    }
    out
}

#[cfg(test)]
mod tests {
    use super::*;

    fn dimm(size: u16, rated: u16, conf: u16) -> Vec<u8> {
        let mut s = vec![0u8; 0x28];
        s[0] = 17;
        s[1] = 0x28;
        s[0x0C..0x0E].copy_from_slice(&size.to_le_bytes());
        s[0x10] = 1;
        s[0x12] = 0x22;
        s[0x15..0x17].copy_from_slice(&rated.to_le_bytes());
        s[0x17] = 2;
        s[0x1C..0x20].copy_from_slice(&32768u32.to_le_bytes());
        s[0x20..0x22].copy_from_slice(&conf.to_le_bytes());
        if size == 0 {
            s[0x10] = 0;
            s[0x17] = 0;
            s.extend([0, 0]);
        } else {
            s.extend(b"DIMM_A2\0G.Skill\0\0");
        }
        s
    }

    #[test]
    fn lee_modulos_placa_y_chasis() {
        let mut t = vec![2, 8, 0, 0, 1, 2, 0, 0];
        t.extend(b"ASUS\0ROG STRIX B650\0\0");
        t.extend([3, 9, 0, 0, 0, 10, 0, 0, 0, 0, 0]);
        t.extend(dimm(0x7FFF, 6000, 4800));
        t.extend(dimm(0, 0, 0));
        t.extend([127, 4, 0, 0, 0, 0]);
        let r = parse(&t);
        assert_eq!(r.board, "ASUS ROG STRIX B650");
        assert!(r.is_laptop);
        assert_eq!((r.slots, r.modules.len()), (2, 1));
        let m = &r.modules[0];
        assert_eq!((m.size_mb, m.rated_mts, m.configured_mts), (32768, Some(6000), Some(4800)));
        assert_eq!((m.kind.as_deref(), m.slot.as_str(), m.manufacturer.as_deref()), (Some("DDR5"), "DIMM_A2", Some("G.Skill")));
    }

    #[test]
    fn tabla_corrupta_no_rompe() {
        for n in 0..60 {
            parse(&dimm(16384, 3200, 3200)[..n.min(57)]);
        }
        parse(&[17, 255, 0, 0]);
        parse(&[17, 0, 0, 0]);
    }
}
