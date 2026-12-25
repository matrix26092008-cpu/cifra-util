//! Detección de juegos: Steam, Epic, GOG, Riot y añadidos a mano.
use crate::model::{Game, Process};
use std::fs;
use std::path::Path;

/// Valores de una clave en un VDF/ACF de Valve ("clave" "valor"), deshaciendo los escapes.
pub fn vdf_values(text: &str, key: &str) -> Vec<String> {
    text.lines()
        .filter_map(|l| {
            let mut toks = vec![];
            let mut cur: Option<String> = None;
            let mut it = l.trim().chars();
            while let Some(c) = it.next() {
                match (c, &mut cur) {
                    ('"', None) => cur = Some(String::new()),
                    ('"', Some(_)) => toks.extend(cur.take()),
                    ('\\', Some(s)) => s.extend(it.next()),
                    (c, Some(s)) => s.push(c),
                    _ => {}
                }
            }
            (toks.len() == 2 && toks[0].eq_ignore_ascii_case(key)).then(|| toks.swap_remove(1))
        })
        .collect()
}

pub fn steam(root: &Path) -> Vec<Game> {
    let text = fs::read_to_string(root.join("steamapps/libraryfolders.vdf")).unwrap_or_default();
    let mut libs = vdf_values(&text, "path");
    libs.push(root.to_string_lossy().into_owned());
    let mut out = vec![];
    for lib in libs {
        let apps = Path::new(&lib).join("steamapps");
        for f in fs::read_dir(&apps).into_iter().flatten().flatten() {
            let n = f.file_name().to_string_lossy().into_owned();
            if !(n.starts_with("appmanifest_") && n.ends_with(".acf")) {
                continue;
            }
            let t = fs::read_to_string(f.path()).unwrap_or_default();
            let one = |k| vdf_values(&t, k).into_iter().next();
            let (Some(id), Some(name), Some(dir)) = (one("appid"), one("name"), one("installdir")) else { continue };
            // Componentes de Steam que no son juegos.
            if id == "228980" || name.starts_with("Steam Linux Runtime") || name.starts_with("Proton ") {
                continue;
            }
            let path = apps.join("common").join(dir);
            if path.is_dir() {
                out.push(Game { id: format!("steam:{id}"), name, source: "Steam".into(), path: path.to_string_lossy().into() });
            }
        }
    }
    out
}

pub fn epic(manifests: &Path) -> Vec<Game> {
    let mut out = vec![];
    for f in fs::read_dir(manifests).into_iter().flatten().flatten() {
        if f.path().extension().is_none_or(|e| e != "item") {
            continue;
        }
        let Ok(j) = serde_json::from_str::<serde_json::Value>(&fs::read_to_string(f.path()).unwrap_or_default()) else { continue };
        let is_game = j["AppCategories"].as_array().is_none_or(|a| a.iter().any(|c| c == "games"));
        if let (true, Some(n), Some(p), Some(id)) =
            (is_game, j["DisplayName"].as_str(), j["InstallLocation"].as_str(), j["AppName"].as_str())
        {
            out.push(Game { id: format!("epic:{id}"), name: n.into(), source: "Epic Games".into(), path: p.into() });
        }
    }
    out
}

pub fn riot(metadata: &Path) -> Vec<Game> {
    let mut out = vec![];
    for d in fs::read_dir(metadata).into_iter().flatten().flatten() {
        let id = d.file_name().to_string_lossy().into_owned();
        let name = match id.split('.').next().unwrap_or("") {
            "valorant" => "VALORANT",
            "league_of_legends" => "League of Legends",
            "bacon" => "Legends of Runeterra",
            _ => continue,
        };
        let yaml = fs::read_to_string(d.path().join(format!("{id}.product_settings.yaml"))).unwrap_or_default();
        let path = yaml.lines().find_map(|l| l.strip_prefix("product_install_full_path:")).map(|p| p.trim().trim_matches('"').to_string());
        if let Some(path) = path.filter(|p| !p.is_empty()) {
            out.push(Game { id: format!("riot:{id}"), name: name.into(), source: "Riot".into(), path });
        }
    }
    out
}

pub fn norm(p: &str) -> String {
    p.replace('/', "\\").trim_end_matches('\\').to_lowercase()
}

const HELPERS: [&str; 10] =
    ["crashhandler", "crashreport", "crashpad", "launcher", "easyanticheat", "battleye", "beservice", "unins", "redist", "webhelper"];

/// Juego en ejecución: proceso con más memoria cuya ruta cuelga de la carpeta de un juego.
pub fn running(games: &[Game], procs: &[Process]) -> Option<(Game, u32, String)> {
    let dirs: Vec<(String, &Game)> = games.iter().filter(|g| !g.path.is_empty()).map(|g| (norm(&g.path), g)).collect();
    procs
        .iter()
        .filter(|p| !HELPERS.iter().any(|h| p.name.to_lowercase().contains(h)))
        .filter_map(|p| {
            let path = norm(p.path.as_deref()?);
            let g = dirs.iter().find(|(d, _)| path == *d || path.strip_prefix(d.as_str()).is_some_and(|r| r.starts_with('\\')))?.1;
            Some((g, p))
        })
        .max_by_key(|(_, p)| p.mem)
        .map(|(g, p)| (g.clone(), p.pid, p.name.clone()))
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn vdf() {
        let t = "\"libraryfolders\"\n{\n \"0\"\n {\n  \"path\"\t\t\"D:\\\\Steam Games\"\n  \"label\" \"\"\n }\n}";
        assert_eq!(vdf_values(t, "path"), vec!["D:\\Steam Games"]);
        assert_eq!(vdf_values("\"name\" \"The \\\"Best\\\"\"", "name"), vec!["The \"Best\""]);
        assert!(vdf_values("\"sin cerrar", "x").is_empty());
    }
    #[test]
    fn steam_desde_disco() {
        let d = std::env::temp_dir().join(format!("nexus-steam-{}", std::process::id()));
        fs::create_dir_all(d.join("steamapps/common/CS2")).unwrap();
        fs::write(d.join("steamapps/appmanifest_730.acf"), "\"AppState\"\n{\n\"appid\" \"730\"\n\"name\" \"Counter-Strike 2\"\n\"installdir\" \"CS2\"\n}").unwrap();
        fs::write(d.join("steamapps/appmanifest_1.acf"), "\"appid\" \"1\"\n\"name\" \"Borrado\"\n\"installdir\" \"nada\"").unwrap();
        let g = steam(&d);
        fs::remove_dir_all(&d).unwrap();
        assert_eq!(g.len(), 1);
        assert_eq!((g[0].id.as_str(), g[0].name.as_str()), ("steam:730", "Counter-Strike 2"));
    }
    #[test]
    fn proceso_del_juego() {
        let g = vec![Game { id: "1".into(), name: "X".into(), source: "".into(), path: r"D:\Games\X".into() }];
        let p = |pid, path: &str, mem| Process { pid, name: path.rsplit('\\').next().unwrap().into(), path: Some(path.into()), mem, ..Default::default() };
        let ps = [
            p(1, r"D:\Games\X\UnityCrashHandler64.exe", 9_000),
            p(2, r"d:\games\x\bin\X.exe", 500),
            p(3, r"D:\Games\X2\X2.exe", 8_000),
            p(4, r"D:\Games\X\tool.exe", 5),
        ];
        assert_eq!(running(&g, &ps).unwrap().1, 2);
        assert!(running(&g, &ps[2..3]).is_none());
    }
}
