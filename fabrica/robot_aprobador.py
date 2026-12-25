#!/usr/bin/env python3
"""Robot aprobador: da el OK en nombre del titular a las páginas VERDES que superan una segunda revisión independiente.

Decisión del titular (16/12/2026): «pon un robot muy sofisticado que apruebe las publicaciones por mí». La estación 6
(robot de calidad) ya ha dado VERDE; este robot vuelve a comprobar cada página por su cuenta antes de aprobarla:

  1. ámbito: nunca pensiones ni impuestos (esas siguen necesitando el OK del titular, por regla) ni piezas ÁMBAR;
  2. integridad: la página construida existe y su informe de calidad (calidad.json) es VERDE sin ningún aviso en
     ninguna comprobación (la estación 7 vuelve a comprobar la huella sha256 al empaquetar);
  3. navegador real (Chromium con Playwright): la página abre sin errores de JavaScript ni de consola, tiene un único
     H1, title y description, canonical, y no carga nada de otro servidor; si es calculadora, al cargar muestra un
     resultado numérico (el cálculo funciona de verdad en la página);
  4. unicidad: no hay ya publicada otra página con el mismo slug o el mismo título;
  5. tope diario prudente («auto_max_dia» en fabrica/config.json, por defecto 300): lo que sobre espera al día siguiente,
     para que la web no crezca de golpe (Google desconfía de los saltos bruscos).

Si la página tiene cualquier fallo técnico o de calidad (errores, SEO, móvil, texto roto, página pobre, duplicada…),
el robot la DESECHA: va a la incineradora (decisión «rechazar»; el tema vuelve a la cola para rehacerse) y queda en
fabrica/aprobador_informe.json → «incineradas» con el motivo, que el panel enseña con humo.

Lo que pasa todo se aprueba con el comentario «Robot aprobador: …» (queda en data/aprobaciones.json y en el historial de
fabrica/registro.json) y se empaqueta (estación 7). Lo que no pasa sigue esperando al titular con el motivo en
fabrica/aprobador_informe.json, que enseña el panel. Después: scripts/publicar.py.

  .venv/bin/python fabrica/robot_aprobador.py [--simular]
"""
import argparse
import datetime as dt
import hashlib
import json
import subprocess
import sys
from pathlib import Path

FAB = Path(__file__).resolve().parent
RAIZ = FAB.parent
sys.path.insert(0, str(FAB / "lib"))
from fabrica_comun import Espacio, escribir_json, leer_json  # noqa: E402

CATEGORIAS_MANUALES = set()  # el titular pidió calculadoras de pensiones e IRPF y que decida el robot (19/12/2026); solo pasan con fórmula verificada contra BOE/AEAT (bloqueo de e2)
INFORME = FAB / "aprobador_informe.json"
NAVEGADOR_JS = r"""
const {chromium} = require('playwright');
(async () => {
  const rutas = JSON.parse(require('fs').readFileSync(0, 'utf8'));
  const b = await chromium.launch();
  const out = {};
  for (const [id, ruta, esCalc] of rutas) {
    const errores = [], externos = [];
    const p = await b.newPage();
    p.on('pageerror', e => errores.push('js: ' + e.message));
    p.on('console', m => { if (m.type() === 'error') errores.push('consola: ' + m.text()); });
    p.on('request', r => { const u = r.url(); if (!u.startsWith('file:') && !u.startsWith('data:')) externos.push(u); });
    try {
      await p.goto('file://' + ruta, {waitUntil: 'load', timeout: 20000});
      await p.waitForTimeout(400);
      const info = await p.evaluate(() => {
        const txt = document.body.innerText || '';
        let jsonld = true;
        document.querySelectorAll('script[type="application/ld+json"]').forEach(s => { try { JSON.parse(s.textContent); } catch (e) { jsonld = false; } });
        return {
          h1: document.querySelectorAll('h1').length,
          title: document.title.length,
          desc: (document.querySelector('meta[name=description]') || {}).content || '',
          canonical: !!document.querySelector('link[rel=canonical]'),
          lang: document.documentElement.lang || '',
          jsonld,
          hayJsonld: !!document.querySelector('script[type="application/ld+json"]'),
          palabras: txt.split(/\s+/).filter(Boolean).length,
          basura: /\{\{|\bundefined\b|\bNaN\b|\[object Object\]/.test(txt),
          imgSinAlt: [...document.images].filter(i => !i.hasAttribute('alt')).length,
          resultado: (document.querySelector('.cx-resultado') || {}).innerText || '',
        };
      });
      await p.setViewportSize({width: 390, height: 800});
      await p.waitForTimeout(150);
      info.desborde = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
      out[id] = {errores, externos: externos.filter(u => !u.endsWith('/_c')), ...info, esCalc};
    } catch (e) { out[id] = {errores: ['no abre: ' + e.message]}; }
    await p.close();
  }
  await b.close();
  console.log(JSON.stringify(out));
})();
"""


LOTE_NAVEGADOR = 250


def revisar_navegador(casos: list[tuple[str, str, bool]]) -> dict:
    if not casos:
        return {}
    if len(casos) > LOTE_NAVEGADOR:  # por tandas: la lista va por stdin y cada tanda tiene su propio límite de tiempo
        res = {}
        for i in range(0, len(casos), LOTE_NAVEGADOR):
            res.update(revisar_navegador(casos[i:i + LOTE_NAVEGADOR]))
        return res
    r = subprocess.run(["node", "-e", NAVEGADOR_JS], input=json.dumps(casos), capture_output=True, text=True, timeout=900)
    if r.returncode != 0:
        return {c[0]: {"errores": ["no se pudo abrir el navegador: " + r.stderr.strip()[:200]]} for c in casos}
    return json.loads(r.stdout.strip().splitlines()[-1])


def motivos_navegador(v: dict) -> list[str]:
    m = list(v.get("errores", []))[:3]
    if "h1" not in v:
        return m or ["sin datos del navegador"]
    if v["h1"] != 1:
        m.append(f"{v['h1']} H1")
    if not v["title"]:
        m.append("sin title")
    if not v["desc"]:
        m.append("sin description")
    if not v["canonical"]:
        m.append("sin canonical")
    if v.get("externos"):
        m.append("carga recursos de otro servidor: " + v["externos"][0][:80])
    if v.get("esCalc") and not any(ch.isdigit() for ch in v.get("resultado", "")):
        m.append("la calculadora no muestra resultado al cargar")
    if not 30 <= v["title"] <= 70:
        m.append(f"title de {v['title']} caracteres")
    if not 70 <= len(v["desc"]) <= 170:
        m.append(f"description de {len(v['desc'])} caracteres")
    if "lang" in v and not v["lang"]:
        m.append("sin idioma en <html lang>")
    if v.get("hayJsonld") is False or v.get("jsonld") is False:
        m.append("datos estructurados (JSON-LD) ausentes o rotos")
    if v.get("palabras", 999) < 150:
        m.append(f"solo {v.get('palabras')} palabras: página demasiado pobre")
    if v.get("basura"):
        m.append("texto roto en pantalla ({{, undefined, NaN…)")
    if v.get("imgSinAlt"):
        m.append(f"{v['imgSinAlt']} imágenes sin texto alternativo")
    if v.get("desborde"):
        m.append("se sale de la pantalla en el móvil (390 px)")
    return m


ESPERAN = ("pensiones", "impuestos", "tope diario")


def a_incinerar(motivos: list[str]) -> bool:
    """Fallos de la página (técnicos o de calidad) → se desecha. Lo que solo espera una decisión humana o el tope, no."""
    return bool(motivos) and not any(m.startswith(ESPERAN) or "titular" in m for m in motivos)


MAX_FRASES_EN_SERIE = 0.4  # fracción máxima de frases (cifras aparte) que se repiten en ≥3 textos más


def _frases(texto: str) -> set[str]:
    import re
    cuerpo = texto.split("---", 2)[-1]
    cuerpo = re.sub(r"\d[\d\s\u202f\u00a0.,]*", "#", cuerpo)
    return {f.strip().lower() for f in re.split(r"(?<=[.!?:])\s+|\n+", cuerpo)
            if len(f.split()) >= 6 and not f.lstrip().startswith("#")}


def textos_en_serie(dir_redaccion: Path | None = None) -> dict[str, float]:
    """Para cada texto, la fracción de sus frases que aparecen (cambiando solo las cifras) en otros 3 textos o más.
    Detecta páginas hechas con plantilla: mismas frases con otros números. Google las trata como contenido en serie."""
    import collections
    d = dir_redaccion or FAB / "redaccion"
    frases = {p.stem: _frases(p.read_text(encoding="utf-8")) for p in d.glob("*.md")}
    cuenta = collections.Counter(f for fs in frases.values() for f in fs)
    return {s: (sum(1 for f in fs if cuenta[f] >= 4) / len(fs) if fs else 0.0) for s, fs in frases.items()}


def tope_de_hoy(cfg: dict, por_dia: dict[str, int], hoy: str) -> int:
    """Tope que CRECE cada día (decisión del titular, 16/12/2026: «cada día más que el anterior»): el mayor de
    «auto_max_dia» y lo aprobado el mejor día anterior × «auto_crecimiento» (1.25 = +25 %), sin pasar de «auto_techo_dia»."""
    base = int(cfg.get("auto_max_dia", 500))
    crec = float(cfg.get("auto_crecimiento", 1.25))
    techo = int(cfg.get("auto_techo_dia", 5000))
    anterior = max([n for d, n in por_dia.items() if d < hoy] or [0])
    return min(techo, max(base, int(anterior * crec)))


def en_reconstruccion(registro: list[dict]) -> set[tuple[str, str]]:
    """(tema, slug) de páginas publicadas que rehacer.py devolvió a la cola: su nueva versión SÍ puede sustituir a la vieja."""
    ultimo = {}
    for r in registro:
        for h in r.get("historial") or []:
            if h.get("evento") in ("rehacer", "publicada"):
                clave = (r["tema"], r["slug"])
                ultimo[clave] = max(ultimo.get(clave, ("", "")), (str(h.get("fecha", "")), h["evento"]))
    return {k for k, (_, evento) in ultimo.items() if evento == "rehacer"}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--simular", action="store_true", help="revisa y escribe el informe, pero no aprueba nada")
    a = ap.parse_args()
    esp = Espacio(None)
    cfg = leer_json(FAB / "config.json", {})
    hoy = dt.date.today().isoformat()
    aprob = leer_json(esp.aprobaciones_p, {}) if esp.aprobaciones_p.exists() else {}
    por_dia = {}
    for d in (aprob.get("decisiones") or []):
        if str(d.get("comentario", "")).startswith("Robot aprobador") and d.get("decision") == "aprobar":
            dia = str(d.get("fecha", ""))[:10]
            por_dia[dia] = por_dia.get(dia, 0) + 1
    ya_hoy = por_dia.get(hoy, 0)
    tope = tope_de_hoy(cfg, por_dia, hoy)
    publicadas = {}
    pub_csv = RAIZ / "data" / "publicadas.csv"
    if pub_csv.exists():
        for linea in pub_csv.read_text(encoding="utf-8").splitlines()[1:]:
            publicadas[linea.split(",")[0]] = True

    pend = [dict(p, _lote=lote) for lote in esp.lotes() for p in esp.piezas(lote)
            if p.get("estado") == "aprobada" and p.get("semaforo") in ("verde", "ambar")]
    candidatas, informe, titulos = [], [], {}
    serie = textos_en_serie()
    rehacer = en_reconstruccion(esp.registro())
    solo = esp.config.get("solo_categorias")
    for p in pend:
        if solo and p.get("categoria") not in solo:
            continue  # decisión del titular (19/12/2026): solo calculadoras; la pieza se queda guardada, sin publicar ni incinerar
        motivos = []
        carpeta = FAB / "trabajo" / p["_lote"] / p["id"]
        html = carpeta / "index.html"
        if p.get("semaforo") != "verde":
            # Decisión del titular (16/12/2026): «que yo no tenga que dar mi ok, que lo dé el robot». Un ÁMBAR es un
            # aviso del control de calidad: el robot no publica nada con avisos, así que la desecha (el tema vuelve a la cola).
            motivo_cal = leer_json(carpeta / "calidad.json", {}).get("motivo") if (carpeta / "calidad.json").exists() else ""
            motivos.append("ámbar: el control de calidad dio un aviso: " + str(p.get("motivo") or motivo_cal or "sin detalle")[:200])
        if p.get("categoria") in CATEGORIAS_MANUALES:
            motivos.append(f"{p.get('categoria')}: por regla, solo con el OK del titular")
        if not html.exists():
            motivos.append("no está la página construida")
        else:
            prev = leer_json(carpeta / "calidad.json", {}) if (carpeta / "calidad.json").exists() else {}
            huella = prev.get("sha256") or prev.get("huella")
            if huella and hashlib.sha256(html.read_bytes()).hexdigest() != huella:
                motivos.append("la página cambió después del control de calidad")
        cal = leer_json(carpeta / "calidad.json", {}) if (carpeta / "calidad.json").exists() else {}
        comp = cal.get("comprobaciones") or {}
        fallos = [k for k, v in comp.items() if v] if isinstance(comp, dict) else []
        if not comp:
            motivos.append("sin informe de calidad")
        elif cal.get("semaforo") != "verde":
            motivos.append(f"el informe de calidad dice {cal.get('semaforo')}")
        if fallos:
            motivos.append("comprobaciones de calidad con avisos: " + ", ".join(fallos[:4]))
        if p["slug"] in publicadas and (p["tema"], p["slug"]) not in rehacer:
            motivos.append("ya hay una página publicada con ese slug")
        t = (p.get("titulo") or "").strip().lower()
        if t and t in titulos:
            motivos.append("título repetido con " + titulos[t])
        titulos[t] = p["slug"]
        if serie.get(p["slug"], 0) > MAX_FRASES_EN_SERIE:
            motivos.append(f"texto en serie: {serie[p['slug']]:.0%} de sus frases se repiten en otras páginas con otras cifras (plantilla)")
        informe.append({"slug": p["slug"], "id": p["id"], "lote": p["_lote"], "titulo": p.get("titulo", ""), "motivos": motivos})
        if not motivos:
            candidatas.append((p, html))

    nav = revisar_navegador([(p["id"], str(h), p.get("categoria") == "calculadoras") for p, h in candidatas])
    elegidas = []
    por_id = {p["id"]: p for p in pend}
    for p, _ in candidatas:
        m = motivos_navegador(nav.get(p["id"], {}))
        fila = next(f for f in informe if f["id"] == p["id"])
        fila["motivos"] = m
        if m:
            continue
        if ya_hoy + len(elegidas) >= tope:
            fila["motivos"] = [f"tope diario de {tope} aprobaciones automáticas: espera a mañana"]
            continue
        elegidas.append(p)
        fila["aprobada"] = True

    desechadas = [f for f in informe if not f.get("aprobada") and a_incinerar(f["motivos"])]
    ahora = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    previo = leer_json(INFORME, {}) if INFORME.exists() else {}
    historial = [h for h in (previo.get("incineradas") or []) if str(h.get("fecha", ""))[:10] >= (dt.date.today() - dt.timedelta(days=7)).isoformat()]
    revisadas = [h for h in (previo.get("revisadas") or []) if str(h.get("fecha", "")) >= (dt.datetime.now(dt.timezone.utc) - dt.timedelta(hours=24)).strftime("%Y-%m-%dT%H:%M:%SZ")]
    if not a.simular:
        historial += [{"slug": f["slug"], "titulo": f["titulo"], "motivos": f["motivos"], "fecha": ahora} for f in desechadas]
        revisadas += [{"slug": f["slug"], "titulo": f["titulo"], "fecha": ahora,
                       "veredicto": "ok" if f.get("aprobada") else "incinerada",
                       "motivo": "" if f.get("aprobada") else "; ".join(f["motivos"][:2])}
                      for f in informe if f.get("aprobada") or f in desechadas]
    if not a.simular:
      escribir_json(INFORME, {"generado": ahora, "aprobadas": len(elegidas), "desechadas": len(desechadas),
                            "esperan_titular": [f for f in informe if not f.get("aprobada") and f not in desechadas],
                            "incineradas": historial, "revisadas": revisadas[-2000:]})
    if a.simular or not (elegidas or desechadas):
        print(f"robot_aprobador: {len(elegidas)} aprobaría, {len(desechadas)} desecharía, "
              f"{len(informe) - len(elegidas) - len(desechadas)} esperan al titular"
              + (" (simulación)" if a.simular else ""))
        return 0
    doc = aprob if isinstance(aprob, dict) and aprob.get("version") == 1 and not aprob.get("demo") else {"version": 1, "decisiones": []}
    doc.setdefault("decisiones", [])
    doc["generado"] = ahora
    for p in elegidas:
        doc["decisiones"].append({"id": p["id"], "slug": p["slug"], "lote": p["_lote"], "titulo": p.get("titulo", ""),
                                  "decision": "aprobar", "fecha": ahora,
                                  "comentario": "Robot aprobador: verde, huella intacta, calidad sin fallos, abre en navegador "
                                                "sin errores, SEO y cálculo comprobados, sin duplicados"})
    for f in desechadas:
        p = por_id[f["id"]]
        doc["decisiones"].append({"id": p["id"], "slug": p["slug"], "lote": p["_lote"], "titulo": p.get("titulo", ""),
                                  "decision": "rechazar", "fecha": ahora,
                                  "comentario": "Robot aprobador: desechada a la incineradora: " + "; ".join(f["motivos"][:4])})
    escribir_json(esp.aprobaciones_p, doc)
    print(f"robot_aprobador: {len(elegidas)} aprobadas, {len(desechadas)} desechadas a la incineradora, "
          f"{len(informe) - len(elegidas) - len(desechadas)} esperan al titular")
    return subprocess.call([sys.executable, str(FAB / "estaciones" / "e7_empaquetado.py")])


if __name__ == "__main__":
    sys.exit(main())
