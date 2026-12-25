//! Estadística de las mediciones. Solo se declara una mejora si supera el ruido.
use serde::{Deserialize, Serialize};

pub fn mean(v: &[f64]) -> Option<f64> {
    (!v.is_empty()).then(|| v.iter().sum::<f64>() / v.len() as f64)
}

/// Jitter como media de las diferencias absolutas entre latencias consecutivas.
pub fn jitter(v: &[f64]) -> Option<f64> {
    (v.len() >= 2).then(|| v.windows(2).map(|w| (w[1] - w[0]).abs()).sum::<f64>() / (v.len() - 1) as f64)
}

pub fn median(v: &[f64]) -> Option<f64> {
    if v.is_empty() {
        return None;
    }
    let mut s = v.to_vec();
    s.sort_by(f64::total_cmp);
    let m = s.len() / 2;
    Some(if s.len() % 2 == 1 { s[m] } else { (s[m - 1] + s[m]) / 2.0 })
}

/// FPS del 1 % de fotogramas más lentos (media de sus tiempos), a partir de ms por fotograma.
pub fn low1(frames: &[f64]) -> Option<f64> {
    if frames.len() < 100 {
        return None;
    }
    let mut s = frames.to_vec();
    s.sort_by(|a, b| b.total_cmp(a));
    let n = (s.len() / 100).max(1);
    mean(&s[..n]).filter(|m| *m > 0.0).map(|m| 1000.0 / m)
}

#[derive(Clone, Debug, PartialEq, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Comparison {
    pub metric: String,
    pub unit: String,
    pub before: Option<f64>,
    pub after: Option<f64>,
    pub delta_pct: Option<f64>,
    /// "improved" | "worse" | "noise" | "insufficient"
    pub verdict: String,
}

fn var(v: &[f64], m: f64) -> f64 {
    v.iter().map(|x| (x - m).powi(2)).sum::<f64>() / (v.len() - 1) as f64
}

/// Compara dos series con la t de Welch. Exige ≥5 muestras, |t| ≥ 3 y un cambio ≥ 3 %.
pub fn compare(metric: &str, unit: &str, before: &[f64], after: &[f64], lower_is_better: bool) -> Comparison {
    let (mb, ma) = (mean(before), mean(after));
    let mut c = Comparison {
        metric: metric.into(),
        unit: unit.into(),
        before: mb,
        after: ma,
        delta_pct: None,
        verdict: "insufficient".into(),
    };
    let (Some(b), Some(a)) = (mb, ma) else { return c };
    if b.abs() > f64::EPSILON {
        c.delta_pct = Some((a - b) / b * 100.0);
    }
    if before.len() < 5 || after.len() < 5 {
        return c;
    }
    let se = (var(before, b) / before.len() as f64 + var(after, a) / after.len() as f64).sqrt();
    let t = if se > 0.0 { (a - b).abs() / se } else if a == b { 0.0 } else { f64::INFINITY };
    c.verdict = if t < 3.0 || c.delta_pct.is_none_or(|d| d.abs() < 3.0) {
        "noise"
    } else if (a < b) == lower_is_better {
        "improved"
    } else {
        "worse"
    }
    .into();
    c
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn basicas() {
        assert_eq!(jitter(&[10.0, 14.0, 12.0]), Some(3.0));
        assert_eq!(jitter(&[1.0]), None);
        assert_eq!(median(&[3.0, 1.0, 2.0, 10.0]), Some(2.5));
        let mut f = vec![10.0; 198];
        f.extend([50.0, 50.0]);
        assert_eq!(low1(&f), Some(20.0));
    }
    #[test]
    fn no_declara_mejora_con_ruido_o_pocas_muestras() {
        let v = |b: &[f64], a: &[f64]| compare("x", "ms", b, a, true).verdict;
        assert_eq!(v(&[20.0, 25.0, 18.0, 22.0, 30.0], &[19.0, 24.0, 18.0, 23.0, 27.0]), "noise");
        assert_eq!(v(&[20.0, 21.0], &[10.0, 11.0]), "insufficient");
        assert_eq!(v(&[20.0, 21.0, 20.0, 21.0, 20.0], &[10.0, 11.0, 10.0, 11.0, 10.0]), "improved");
        assert_eq!(v(&[10.0, 11.0, 10.0, 11.0, 10.0], &[20.0, 21.0, 20.0, 21.0, 20.0]), "worse");
        assert_eq!(v(&[5.0; 6], &[5.0; 6]), "noise");
        assert_eq!(v(&[], &[1.0]), "insufficient");
    }
}
