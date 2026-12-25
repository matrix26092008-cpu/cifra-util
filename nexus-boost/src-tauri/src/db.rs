//! Persistencia SQLite: ajustes, diario de cambios, historial, mediciones y registro.
use crate::change::{Target, Val};
use crate::model::*;
use rusqlite::{params, Connection, OptionalExtension};
use serde::{Deserialize, Serialize};
use std::path::Path;
use std::sync::{Mutex, MutexGuard};

pub struct Db(Mutex<Connection>);

#[derive(Clone, Debug, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct JournalEntry {
    pub id: i64,
    pub ts: i64,
    pub opt_id: String,
    pub label: String,
    pub session: Option<String>,
    pub target: Target,
    pub original: Val,
    pub applied: Val,
    /// "pending" | "applied" | "reverted" | "failed"
    pub status: String,
    pub reverted_ts: Option<i64>,
}

#[derive(Clone, Debug, Serialize)]
pub struct LogEvent {
    pub id: i64,
    pub ts: i64,
    pub level: String,
    pub kind: String,
    pub message: String,
}

#[derive(Clone, Debug, Default, Serialize)]
#[serde(rename_all = "camelCase")]
pub struct HistoryPoint {
    pub ts: i64,
    pub cpu: Option<f64>,
    pub gpu: Option<f64>,
    pub ram: Option<f64>,
    pub cpu_temp: Option<f64>,
    pub gpu_temp: Option<f64>,
    pub ping: Option<f64>,
    pub jitter: Option<f64>,
    pub loss: Option<f64>,
    pub fps: Option<f64>,
    pub hz: Option<f64>,
}

#[derive(Clone, Debug, Serialize, Deserialize)]
#[serde(rename_all = "camelCase")]
pub struct Benchmark {
    pub id: i64,
    pub ts: i64,
    pub label: String,
    pub game: Option<String>,
    pub seconds: u32,
    pub cpu: Vec<f64>,
    pub gpu: Vec<f64>,
    pub ram_mb: Vec<f64>,
    pub cpu_temp: Vec<f64>,
    pub gpu_temp: Vec<f64>,
    pub ping: Vec<f64>,
    pub fps: Vec<f64>,
    pub low1: Vec<f64>,
}

fn s<E: std::fmt::Display>(e: E) -> String {
    format!("Base de datos: {e}")
}

impl Db {
    pub fn open(path: Option<&Path>) -> R<Self> {
        let c = match path {
            Some(p) => Connection::open(p),
            None => Connection::open_in_memory(),
        }
        .map_err(s)?;
        c.busy_timeout(std::time::Duration::from_secs(5)).map_err(s)?;
        c.execute_batch(
            "PRAGMA journal_mode=WAL; PRAGMA synchronous=NORMAL;
             CREATE TABLE IF NOT EXISTS settings(key TEXT PRIMARY KEY, value TEXT NOT NULL);
             CREATE TABLE IF NOT EXISTS journal(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, opt_id TEXT NOT NULL,
               label TEXT NOT NULL, session TEXT, target TEXT NOT NULL, original TEXT NOT NULL, applied TEXT NOT NULL,
               status TEXT NOT NULL, reverted_ts INTEGER);
             CREATE TABLE IF NOT EXISTS events(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, level TEXT NOT NULL,
               kind TEXT NOT NULL, message TEXT NOT NULL);
             CREATE TABLE IF NOT EXISTS history(ts INTEGER PRIMARY KEY, cpu REAL, gpu REAL, ram REAL, cpu_temp REAL, gpu_temp REAL,
               ping REAL, jitter REAL, loss REAL, fps REAL, hz REAL);
             CREATE TABLE IF NOT EXISTS benchmarks(id INTEGER PRIMARY KEY AUTOINCREMENT, ts INTEGER NOT NULL, json TEXT NOT NULL);
             PRAGMA user_version=1;",
        )
        .map_err(s)?;
        Ok(Db(Mutex::new(c)))
    }

    fn c(&self) -> MutexGuard<'_, Connection> {
        self.0.lock().unwrap_or_else(|p| p.into_inner())
    }

    pub fn get<T: for<'a> Deserialize<'a>>(&self, key: &str) -> Option<T> {
        let v: Option<String> =
            self.c().query_row("SELECT value FROM settings WHERE key=?1", [key], |r| r.get(0)).optional().ok().flatten();
        v.and_then(|v| serde_json::from_str(&v).ok())
    }

    pub fn set<T: Serialize>(&self, key: &str, v: &T) -> R<()> {
        let v = serde_json::to_string(v).map_err(s)?;
        self.c()
            .execute("INSERT INTO settings VALUES(?1,?2) ON CONFLICT(key) DO UPDATE SET value=?2", params![key, v])
            .map(|_| ())
            .map_err(s)
    }

    pub fn journal_add(&self, opt: &str, label: &str, session: Option<&str>, t: &Target, original: &Val, applied: &Val) -> R<i64> {
        let (t, original, applied) = (
            serde_json::to_string(t).map_err(s)?,
            serde_json::to_string(original).map_err(s)?,
            serde_json::to_string(applied).map_err(s)?,
        );
        let c = self.c();
        c.execute(
            "INSERT INTO journal(ts,opt_id,label,session,target,original,applied,status) VALUES(?1,?2,?3,?4,?5,?6,?7,'pending')",
            params![now(), opt, label, session, t, original, applied],
        )
        .map_err(s)?;
        Ok(c.last_insert_rowid())
    }

    pub fn journal_status(&self, id: i64, status: &str) -> R<()> {
        let ts = (status == "reverted").then(now);
        self.c()
            .execute("UPDATE journal SET status=?2, reverted_ts=COALESCE(?3,reverted_ts) WHERE id=?1", params![id, status, ts])
            .map(|_| ())
            .map_err(s)
    }

    pub fn journal_set_original(&self, id: i64, v: &Val) -> R<()> {
        self.c()
            .execute("UPDATE journal SET original=?2 WHERE id=?1", params![id, serde_json::to_string(v).map_err(s)?])
            .map(|_| ())
            .map_err(s)
    }

    /// `active`: solo cambios vigentes. Orden: del más reciente al más antiguo.
    pub fn journal(&self, active: bool) -> R<Vec<JournalEntry>> {
        let c = self.c();
        let filter = if active { "WHERE status IN ('applied','pending')" } else { "" };
        let limit = if active { "" } else { "LIMIT 500" };
        let mut st = c
            .prepare(&format!(
                "SELECT id,ts,opt_id,label,session,target,original,applied,status,reverted_ts FROM journal {filter} ORDER BY id DESC {limit}"
            ))
            .map_err(s)?;
        let rows = st
            .query_map([], |r| {
                let js = |i: usize| -> rusqlite::Result<String> { r.get(i) };
                Ok((r.get(0)?, r.get(1)?, r.get(2)?, r.get(3)?, r.get(4)?, js(5)?, js(6)?, js(7)?, r.get(8)?, r.get(9)?))
            })
            .map_err(s)?;
        rows.map(|r| {
            let (id, ts, opt_id, label, session, t, o, a, status, reverted_ts) = r.map_err(s)?;
            Ok(JournalEntry {
                id,
                ts,
                opt_id,
                label,
                session,
                target: serde_json::from_str(&t).map_err(s)?,
                original: serde_json::from_str(&o).map_err(s)?,
                applied: serde_json::from_str(&a).map_err(s)?,
                status,
                reverted_ts,
            })
        })
        .collect()
    }

    pub fn log(&self, level: &str, kind: &str, message: &str) {
        let _ = self
            .c()
            .execute("INSERT INTO events(ts,level,kind,message) VALUES(?1,?2,?3,?4)", params![now(), level, kind, message]);
    }

    pub fn events(&self, limit: u32) -> R<Vec<LogEvent>> {
        let c = self.c();
        let mut st = c.prepare("SELECT id,ts,level,kind,message FROM events ORDER BY id DESC LIMIT ?1").map_err(s)?;
        let rows = st
            .query_map([limit], |r| {
                Ok(LogEvent { id: r.get(0)?, ts: r.get(1)?, level: r.get(2)?, kind: r.get(3)?, message: r.get(4)? })
            })
            .map_err(s)?;
        rows.collect::<Result<_, _>>().map_err(s)
    }

    pub fn history_add(&self, p: &HistoryPoint) -> R<()> {
        self.c()
            .execute(
                "INSERT OR REPLACE INTO history VALUES(?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11)",
                params![p.ts, p.cpu, p.gpu, p.ram, p.cpu_temp, p.gpu_temp, p.ping, p.jitter, p.loss, p.fps, p.hz],
            )
            .map(|_| ())
            .map_err(s)
    }

    /// Historial agrupado para devolver ~300 puntos como máximo.
    pub fn history(&self, minutes: u32) -> R<Vec<HistoryPoint>> {
        let since = now() - minutes as i64 * 60;
        let bucket = (minutes as i64 * 60 / 300).max(1);
        let c = self.c();
        let mut st = c
            .prepare(
                "SELECT MIN(ts),AVG(cpu),AVG(gpu),AVG(ram),MAX(cpu_temp),MAX(gpu_temp),AVG(ping),AVG(jitter),AVG(loss),AVG(fps),AVG(hz)
                 FROM history WHERE ts>=?1 GROUP BY ts/?2 ORDER BY ts/?2",
            )
            .map_err(s)?;
        let rows = st
            .query_map([since, bucket], |r| {
                Ok(HistoryPoint {
                    ts: r.get(0)?,
                    cpu: r.get(1)?,
                    gpu: r.get(2)?,
                    ram: r.get(3)?,
                    cpu_temp: r.get(4)?,
                    gpu_temp: r.get(5)?,
                    ping: r.get(6)?,
                    jitter: r.get(7)?,
                    loss: r.get(8)?,
                    fps: r.get(9)?,
                    hz: r.get(10)?,
                })
            })
            .map_err(s)?;
        rows.collect::<Result<_, _>>().map_err(s)
    }

    pub fn prune(&self, days: u32) -> R<()> {
        let c = self.c();
        c.execute("DELETE FROM history WHERE ts<?1", [now() - days as i64 * 86400]).map_err(s)?;
        c.execute("DELETE FROM events WHERE id <= (SELECT COALESCE(MAX(id),0)-2000 FROM events)", []).map_err(s)?;
        Ok(())
    }

    pub fn benchmark_add(&self, b: &mut Benchmark) -> R<()> {
        let c = self.c();
        c.execute("INSERT INTO benchmarks(ts,json) VALUES(?1,?2)", params![b.ts, serde_json::to_string(b).map_err(s)?]).map_err(s)?;
        b.id = c.last_insert_rowid();
        Ok(())
    }

    pub fn benchmarks(&self) -> R<Vec<Benchmark>> {
        let c = self.c();
        let mut st = c.prepare("SELECT id,json FROM benchmarks ORDER BY id DESC LIMIT 50").map_err(s)?;
        let rows = st.query_map([], |r| Ok((r.get::<_, i64>(0)?, r.get::<_, String>(1)?))).map_err(s)?;
        rows.map(|r| {
            let (id, j) = r.map_err(s)?;
            let mut b: Benchmark = serde_json::from_str(&j).map_err(s)?;
            b.id = id;
            Ok(b)
        })
        .collect()
    }

    pub fn benchmark_delete(&self, id: i64) -> R<()> {
        self.c().execute("DELETE FROM benchmarks WHERE id=?1", [id]).map(|_| ()).map_err(s)
    }
}
