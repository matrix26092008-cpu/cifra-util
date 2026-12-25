//! Motor de cambios: guarda el valor original ANTES de escribir, verifica después
//! y sabe deshacer. Es independiente de la plataforma para poder probarlo.
use crate::change::{needs_admin, validate, Change, Target, Val};
use crate::db::{Db, JournalEntry};
use crate::model::R;
use serde::Serialize;
use std::collections::HashSet;

pub trait Backend: Send + Sync {
    fn read(&self, t: &Target) -> R<Val>;
    /// Escribe el lote. Los cambios que requieren administrador piden UAC una sola vez.
    fn write(&self, batch: &[(Target, Val)]) -> R<()>;
}

pub struct Request {
    pub id: String,
    pub label: String,
    pub changes: Vec<Change>,
}

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct Outcome {
    pub id: String,
    pub label: String,
    pub changed: usize,
    pub error: Option<String>,
}

struct Prepared {
    out: Outcome,
    /// (id en el diario, cambio, original)
    rows: Vec<(i64, Change, Val)>,
}

fn prepare(db: &Db, be: &dyn Backend, r: &Request, session: Option<&str>) -> R<Vec<(i64, Change, Val)>> {
    let mut todo = vec![];
    for c in &r.changes {
        validate(&c.target, &c.value)?;
        let current = be.read(&c.target)?;
        match &c.original {
            Some(o) => todo.push((c.clone(), o.clone())),
            None if c.satisfied_by(&current) => {}
            None => todo.push((c.clone(), current)),
        }
    }
    todo.into_iter()
        .map(|(c, o)| Ok((db.journal_add(&r.id, &r.label, session, &c.target, &o, &c.value)?, c, o)))
        .collect()
}

/// Verifica lo escrito; si algo no coincide deshace la optimización entera.
fn settle(db: &Db, be: &dyn Backend, p: &mut Prepared, write: R<()>) {
    let mut err = write.err();
    if err.is_none() {
        err = p.rows.iter().find_map(|(_, c, _)| match be.read(&c.target) {
            Ok(v) if v == c.value => None,
            Ok(v) => Some(format!("El sistema no conservó el valor pedido (leído: {v:?})")),
            Err(e) => Some(e),
        });
    }
    if let Some(e) = err {
        let undo: Vec<_> = p
            .rows
            .iter()
            .filter(|(_, c, o)| be.read(&c.target).map_or(true, |v| v != *o))
            .map(|(_, c, o)| (c.target.clone(), o.clone()))
            .collect();
        let undone = undo.is_empty() || be.write(&undo).is_ok();
        for (id, ..) in &p.rows {
            // Si no se pudo deshacer, la entrada sigue vigente para reintentar la restauración.
            let _ = db.journal_status(*id, if undone { "failed" } else { "applied" });
        }
        db.log("error", "optimization", &format!("{}: {e}", p.out.label));
        p.out.error = Some(if undone { e } else { format!("{e}. No se pudo deshacer del todo: usa RESTORE DEFAULTS.") });
    } else {
        for (id, ..) in &p.rows {
            let _ = db.journal_status(*id, "applied");
        }
        p.out.changed = p.rows.len();
        if !p.rows.is_empty() {
            db.log("info", "optimization", &format!("Aplicado: {}", p.out.label));
        }
    }
}

pub fn apply(db: &Db, be: &dyn Backend, reqs: &[Request], session: Option<&str>) -> Vec<Outcome> {
    let mut done = vec![];
    let mut admin = vec![];
    for r in reqs {
        let out = Outcome { id: r.id.clone(), label: r.label.clone(), changed: 0, error: None };
        match prepare(db, be, r, session) {
            Err(e) => done.push(Outcome { error: Some(e), ..out }),
            Ok(rows) => {
                let mut p = Prepared { out, rows };
                if p.rows.iter().any(|(_, c, _)| needs_admin(&c.target)) {
                    admin.push(p);
                } else {
                    let w = if p.rows.is_empty() { Ok(()) } else { be.write(&batch(&p)) };
                    settle(db, be, &mut p, w);
                    done.push(p.out);
                }
            }
        }
    }
    if !admin.is_empty() {
        let w = be.write(&admin.iter().flat_map(batch).collect::<Vec<_>>());
        for mut p in admin {
            // Un fallo de lote puede haber aplicado parte: cada optimización se comprueba por separado.
            settle(db, be, &mut p, w.clone());
            done.push(p.out);
        }
    }
    done
}

fn batch(p: &Prepared) -> Vec<(Target, Val)> {
    p.rows.iter().map(|(_, c, _)| (c.target.clone(), c.value.clone())).collect()
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct RevertReport {
    pub restored: usize,
    pub skipped: Vec<String>,
}

/// Restaura entradas del diario, de la más reciente a la más antigua.
/// `force=false` respeta los valores que el usuario haya cambiado después por su cuenta.
pub fn revert(db: &Db, be: &dyn Backend, pick: impl Fn(&JournalEntry) -> bool, force: bool) -> R<RevertReport> {
    let active = db.journal(true)?;
    let picked: HashSet<i64> = active.iter().filter(|e| pick(e)).map(|e| e.id).collect();
    let mut report = RevertReport::default();
    // Por objetivo: valor final que debe quedar y entradas que quedan cerradas.
    let mut plan: Vec<(Target, Val, Vec<i64>)> = vec![];
    for e in active.iter().filter(|e| picked.contains(&e.id)) {
        if let Some(i) = plan.iter().position(|(t, ..)| *t == e.target) {
            plan[i].1 = e.original.clone();
            plan[i].2.push(e.id);
            continue;
        }
        // Hay un cambio posterior que sigue vigente: hereda nuestro original y no se escribe nada.
        let newer = active.iter().filter(|n| n.id > e.id && n.target == e.target && !picked.contains(&n.id)).last();
        if let Some(n) = newer {
            db.journal_set_original(n.id, &e.original)?;
            db.journal_status(e.id, "reverted")?;
            report.restored += 1;
            continue;
        }
        let current = be.read(&e.target);
        if !force && current.as_ref().is_ok_and(|c| *c != e.applied && *c != e.original) {
            report.skipped.push(format!("{}: modificado fuera de NEXUS BOOST, se respeta", e.label));
            db.journal_status(e.id, "reverted")?;
            continue;
        }
        plan.push((e.target.clone(), e.original.clone(), vec![e.id]));
    }
    let todo: Vec<(Target, Val)> = plan
        .iter()
        .filter(|(t, v, _)| be.read(t).map_or(true, |c| c != *v))
        .map(|(t, v, _)| (t.clone(), v.clone()))
        .collect();
    let (admin, user): (Vec<_>, Vec<_>) = todo.into_iter().partition(|(t, _)| needs_admin(t));
    // Uno a uno: un dispositivo desconectado no debe impedir restaurar el resto.
    let mut errors: Vec<String> = user.into_iter().filter_map(|c| be.write(&[c]).err()).collect();
    if !admin.is_empty() {
        errors.extend(be.write(&admin).err());
    }
    let mut pending = 0;
    for (t, v, ids) in plan {
        if be.read(&t).is_ok_and(|c| c == v) {
            for id in ids {
                db.journal_status(id, "reverted")?;
                report.restored += 1;
            }
        } else {
            pending += ids.len();
        }
    }
    if report.restored > 0 {
        db.log("info", "restore", &format!("{} valor(es) originales restaurados", report.restored));
    }
    if pending > 0 {
        let e = format!("Quedan {pending} cambio(s) sin restaurar. {}", errors.join("; "));
        db.log("error", "restore", &e);
        return Err(e);
    }
    Ok(report)
}

/// Tras un cierre inesperado: decide qué pasó con las entradas que quedaron a medias.
pub fn recover(db: &Db, be: &dyn Backend) -> R<()> {
    for e in db.journal(true)?.into_iter().filter(|e| e.status == "pending") {
        let untouched = be.read(&e.target).is_ok_and(|v| v == e.original);
        db.journal_status(e.id, if untouched { "failed" } else { "applied" })?;
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;
    use crate::change::*;
    use std::collections::HashMap;
    use std::sync::Mutex;

    #[derive(Default)]
    struct Fake {
        m: Mutex<HashMap<Target, Val>>,
        deny_admin: bool,
        ignore: Option<Target>,
        batches: Mutex<usize>,
    }
    impl Backend for Fake {
        fn read(&self, t: &Target) -> R<Val> {
            Ok(self.m.lock().unwrap().get(t).cloned().unwrap_or(Val::Absent))
        }
        fn write(&self, b: &[(Target, Val)]) -> R<()> {
            *self.batches.lock().unwrap() += 1;
            if self.deny_admin && b.iter().any(|(t, _)| needs_admin(t)) {
                return Err("UAC cancelado".into());
            }
            for (t, v) in b.iter().filter(|(t, _)| Some(t) != self.ignore.as_ref()) {
                self.m.lock().unwrap().insert(t.clone(), v.clone());
            }
            Ok(())
        }
    }
    fn gm() -> Target {
        reg(Hive::Hkcu, GAMEBAR, "AutoGameModeEnabled")
    }
    fn hags() -> Target {
        reg(Hive::Hklm, GFX_DRIVERS, "HwSchMode")
    }
    fn req(id: &str, c: Vec<(Target, Val)>) -> Request {
        Request { id: id.into(), label: id.into(), changes: c.into_iter().map(|(t, v)| Change::new(t, v)).collect() }
    }
    fn db() -> Db {
        Db::open(None).unwrap()
    }

    #[test]
    fn aplica_y_restaura_incluido_lo_que_no_existia() {
        let (d, f) = (db(), Fake::default());
        f.write(&[(hags(), Val::U32(1))]).unwrap();
        let o = apply(&d, &f, &[req("a", vec![(gm(), Val::U32(1))]), req("b", vec![(hags(), Val::U32(2))])], None);
        assert!(o.iter().all(|o| o.error.is_none() && o.changed == 1));
        assert_eq!(f.read(&hags()).unwrap(), Val::U32(2));
        assert_eq!(revert(&d, &f, |_| true, true).unwrap().restored, 2);
        assert_eq!(f.read(&gm()).unwrap(), Val::Absent);
        assert_eq!(f.read(&hags()).unwrap(), Val::U32(1));
        assert!(d.journal(true).unwrap().is_empty());
    }

    #[test]
    fn no_registra_si_ya_estaba_bien() {
        let (d, f) = (db(), Fake::default());
        let r = Request { id: "a".into(), label: "a".into(), changes: vec![Change::new(gm(), Val::U32(1)).ok_if(Val::Absent)] };
        assert_eq!(apply(&d, &f, &[r], None)[0].changed, 0);
        assert!(d.journal(false).unwrap().is_empty());
        assert_eq!(*f.batches.lock().unwrap(), 0);
    }

    #[test]
    fn uac_cancelado_no_afecta_a_lo_demas() {
        let (d, f) = (db(), Fake { deny_admin: true, ..Default::default() });
        let o = apply(&d, &f, &[req("a", vec![(gm(), Val::U32(1))]), req("b", vec![(hags(), Val::U32(2))])], None);
        assert!(o[0].error.is_none() && o[1].error.as_deref() == Some("UAC cancelado"));
        assert_eq!(d.journal(true).unwrap().len(), 1);
    }

    #[test]
    fn deshace_si_la_verificacion_falla() {
        let (d, f) = (db(), Fake { ignore: Some(hags()), ..Default::default() });
        let q = Target::Reg { hive: Hive::Hklm, path: TCPIP_QOS.into(), name: "Do not use NLA".into() };
        let o = apply(&d, &f, &[req("b", vec![(q.clone(), Val::Str("1".into())), (hags(), Val::U32(2))])], None);
        assert!(o[0].error.is_some());
        assert_eq!(f.read(&q).unwrap(), Val::Absent);
        assert!(d.journal(true).unwrap().is_empty());
    }

    #[test]
    fn cambios_apilados_en_cualquier_orden() {
        for permanent_first in [true, false] {
            let (d, f) = (db(), Fake::default());
            f.write(&[(gm(), Val::U32(0))]).unwrap();
            apply(&d, &f, &[req("perm", vec![(gm(), Val::U32(1))])], None);
            apply(&d, &f, &[req("ses", vec![(gm(), Val::Absent)])], Some("s1"));
            if permanent_first {
                revert(&d, &f, |e| e.session.is_none(), true).unwrap();
                assert_eq!(f.read(&gm()).unwrap(), Val::Absent, "la sesión sigue vigente");
                revert(&d, &f, |e| e.session.is_some(), true).unwrap();
            } else {
                revert(&d, &f, |e| e.session.is_some(), true).unwrap();
                assert_eq!(f.read(&gm()).unwrap(), Val::U32(1));
                revert(&d, &f, |_| true, true).unwrap();
            }
            assert_eq!(f.read(&gm()).unwrap(), Val::U32(0));
        }
    }

    #[test]
    fn respeta_cambios_externos_salvo_forzado() {
        let (d, f) = (db(), Fake::default());
        apply(&d, &f, &[req("a", vec![(hags(), Val::U32(2))])], None);
        f.write(&[(hags(), Val::U32(1))]).unwrap();
        let r = revert(&d, &f, |_| true, false).unwrap();
        assert_eq!((r.restored, r.skipped.len()), (0, 1));
        assert_eq!(f.read(&hags()).unwrap(), Val::U32(1));
    }

    #[test]
    fn rechaza_lo_que_no_esta_en_la_lista_blanca() {
        let (d, f) = (db(), Fake::default());
        let t = reg(Hive::Hklm, r"SYSTEM\CurrentControlSet\Services\WinDefend", "Start");
        assert!(apply(&d, &f, &[req("x", vec![(t, Val::U32(4))])], None)[0].error.is_some());
        assert_eq!(*f.batches.lock().unwrap(), 0);
    }

    #[test]
    fn recupera_pendientes_tras_un_corte() {
        let (d, f) = (db(), Fake::default());
        d.journal_add("a", "a", None, &gm(), &Val::Absent, &Val::U32(1)).unwrap();
        d.journal_add("b", "b", None, &hags(), &Val::U32(1), &Val::U32(2)).unwrap();
        f.write(&[(hags(), Val::U32(2))]).unwrap();
        recover(&d, &f).unwrap();
        assert_eq!(d.journal(true).unwrap().len(), 1);
        revert(&d, &f, |_| true, true).unwrap();
        assert_eq!(f.read(&hags()).unwrap(), Val::U32(1));
    }
}
