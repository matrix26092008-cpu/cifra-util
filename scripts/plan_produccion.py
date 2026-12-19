"""Decide qué fabricar a partir de las visitas reales (data/visitas.csv y data/visitas_paises.csv).

Escribe fabrica/plan_produccion.json, que leen el turno horario y el panel:
  - grupos: calculadoras ordenadas por visitas de los últimos 7 días (y tendencia frente a los 7 anteriores);
  - idiomas: visitas por idioma del lector, deducido del país (ES/MX/AR… → es, US/IE… → en-us, GB → en-gb, DE/AT/CH → de…);
  - acciones: lista ordenada de lo siguiente que hay que producir:
      1. «variante»: la calculadora con visitas que aún no existe en un idioma con lectores;
      2. «vecinas»: más calculadoras del mismo tema que la que más crece;
      3. «cola»: si no hay visitas, la siguiente tanda de fabrica/ideas_calculadoras.md.
Sin IA ni red: solo cuentas sobre los CSV. Uso: .venv/bin/python scripts/plan_produccion.py
"""
import csv
import datetime as dt
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAB = RAIZ / "fabrica"
DATA = RAIZ / "data"
SALIDA = FAB / "plan_produccion.json"

IDIOMA_DE_PAIS = {
    **{p: "es" for p in "ES MX AR CO CL PE VE EC GT CU BO DO HN PY SV NI CR PA UY PR GQ".split()},
    **{p: "en-us" for p in "US IE CA AU NZ IN ZA PH NG SG".split()},
    **{p: "de" for p in "DE AT CH LI LU".split()},
    **{p: "fr" for p in "FR BE MC SN CI MA TN DZ".split()},
    **{p: "en-gb" for p in "GB".split()},
    **{p: "it" for p in "IT SM VA".split()},
}
IDIOMAS = ["es", "en-us", "de", "fr", "it", "en-gb"]
# Visitas de prueba de Claude al montar el contador (15/12/2026): no cuentan como interés real.
PRUEBAS = {("2026-12-15", "/calculadoras/"), ("2026-12-15", "/calculadoras/calculadora-1rm-repeticion-maxima/")}


def leer_csv(ruta: Path) -> list[dict]:
    if not ruta.exists():
        return []
    with open(ruta, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def mapa_rutas() -> dict:
    """ruta pública → tema de calculadora (con grupo e idioma)."""
    sys.path.insert(0, str(FAB / "lib"))
    import idiomas  # noqa: E402
    temas = json.loads((FAB / "temas_manuales.json").read_text(encoding="utf-8"))["temas"]
    m = {}
    for t in temas:
        if t.get("categoria") != "calculadoras":
            continue
        loc = t.get("idioma", "es")
        ruta = (f"/calculadoras/{t['slug']}/" if loc == "es"
                else idiomas.url_publica("", loc, t["slug"]))
        m[ruta] = t
    return m


K_SUAVIZADO = 3  # páginas «ficticias» con la tasa media: evita que 1 visita en 1 página parezca un éxito enorme


def estilo_de(slug: str, temas_slug: dict) -> str:
    """Estilo de una página publicada: cada calculadora por separado (su grupo) y el resto por su tipo de tema."""
    t = temas_slug.get(slug)
    if t and t.get("categoria") == "calculadoras":
        return "calc:" + (t.get("grupo") or t["formula"].split("__")[0])
    if t:
        return t.get("tipo") or t.get("categoria") or "otro"
    return "otro"


def idioma_de_url(url: str) -> str:
    for loc, pref in (("en-us", "/en-us/"), ("de", "/de/"), ("fr", "/fr/"), ("it", "/it/"), ("en-gb", "/en-gb/")):
        if pref in url:
            return loc
    return "es"


def plan(hoy: dt.date | None = None) -> dict:
    """Reparto de la producción por RENDIMIENTO PROPORCIONAL: visitas por página publicada de cada estilo e idioma
    (suavizado hacia la media), no visitas totales. Un estilo con 30 páginas y 60 visitas (2/página) va por delante
    de uno con 5.000 páginas y 1.000 visitas (0,2/página)."""
    hoy = hoy or dt.datetime.now(dt.timezone.utc).date()
    rutas = mapa_rutas()
    temas = list(rutas.values())
    temas_slug = {t["slug"]: t for t in temas}
    try:
        sys.path.insert(0, str(FAB / "lib"))
        from catalogo import catalogo  # noqa: E402
        for t in catalogo().values():
            temas_slug.setdefault(t.get("slug"), t)
    except Exception:  # sin catálogo (p. ej. en tests) basta con las calculadoras
        pass
    grupos_idioma = defaultdict(set)
    for t in temas:
        grupos_idioma[t.get("grupo") or t["formula"].split("__")[0]].add(t.get("idioma", "es"))

    publicadas = {}  # ruta -> (estilo, idioma)
    for f in leer_csv(DATA / "publicadas.csv"):
        url = f.get("url", "")
        ruta = "/" + url.split("://", 1)[-1].split("/", 1)[-1] if "://" in url else url
        publicadas[ruta] = (estilo_de(f.get("slug", ""), temas_slug), idioma_de_url(url))
    for ruta, t in rutas.items():  # calculadoras publicadas sin fila (por si acaso)
        pass

    def ventana(fecha: str) -> int | None:
        d = (hoy - dt.date.fromisoformat(fecha)).days
        return 0 if 0 <= d < 7 else 1 if 7 <= d < 14 else None

    vis_estilo = [Counter(), Counter()]
    vis_idioma_pag = Counter()
    total = 0
    for f in leer_csv(DATA / "visitas.csv"):
        ruta = f.get("url_o_slug") or f.get("ruta") or ""
        if (f["fecha"], ruta) in PRUEBAS:
            continue
        w = ventana(f["fecha"])
        if w is None or ruta not in publicadas:
            continue
        n = int(f.get("visitas") or 0)
        est, loc = publicadas[ruta]
        vis_estilo[w][est] += n
        if w == 0:
            vis_idioma_pag[loc] += n
            total += n

    paginas_estilo, paginas_idioma = Counter(), Counter()
    for est, loc in publicadas.values():
        paginas_estilo[est] += 1
        paginas_idioma[loc] += 1
    media = total / max(1, len(publicadas))

    def tasa(v, p):
        return (v + K_SUAVIZADO * media) / (p + K_SUAVIZADO)

    estilos = []
    for est in paginas_estilo:
        v, p = vis_estilo[0][est], paginas_estilo[est]
        estilos.append({"estilo": est, "paginas": p, "visitas_7d": v, "visitas_7d_antes": vis_estilo[1][est],
                        "visitas_por_pagina": round(v / p, 3), "tasa_suavizada": round(tasa(v, p), 4),
                        "crece": v > vis_estilo[1][est]})
    suma = sum(e["tasa_suavizada"] for e in estilos) or 1
    for e in estilos:
        e["reparto_pct"] = round(100 * e["tasa_suavizada"] / suma, 1) if total else None
    estilos.sort(key=lambda e: (-e["tasa_suavizada"], -e["visitas_7d"], e["estilo"]))

    por_pais, por_idioma = Counter(), Counter()
    for f in leer_csv(DATA / "visitas_paises.csv"):
        if (f["fecha"], f["ruta"]) in PRUEBAS or ventana(f["fecha"]) != 0:
            continue
        n = int(f.get("visitas") or 0)
        por_pais[f["pais"]] += n
        por_idioma[IDIOMA_DE_PAIS.get(f["pais"], "otros")] += n
    # idiomas: lectores por página que ya tenemos en ese idioma (si no hay páginas, cuentan como 1 para no dividir por 0)
    idiomas = sorted(({"idioma": i, "visitas_7d": n, "paginas": paginas_idioma[i],
                       "lectores_por_pagina": round(n / max(1, paginas_idioma[i]), 3)}
                      for i, n in por_idioma.items()), key=lambda x: -x["lectores_por_pagina"])
    lectores = [x["idioma"] for x in idiomas if x["idioma"] in IDIOMAS]

    acciones = []
    for e in estilos:
        if not e["visitas_7d"] or not e["estilo"].startswith("calc:"):
            continue
        g = e["estilo"][5:]
        for loc in lectores or ["en-us", "de", "fr", "it", "en-gb"]:
            if loc not in grupos_idioma.get(g, set()):
                acciones.append({"tipo": "variante", "grupo": g, "idioma": loc, "reparto_pct": e["reparto_pct"],
                                 "motivo": f"{e['visitas_por_pagina']} visitas/página en 7 días; aún no existe en {loc}"})
    for e in [e for e in estilos if e["visitas_7d"] and e["crece"]][:3]:
        acciones.append({"tipo": "vecinas", "grupo": e["estilo"].removeprefix("calc:"), "idioma": lectores[0] if lectores else "es",
                         "reparto_pct": e["reparto_pct"],
                         "motivo": f"rinde {e['visitas_por_pagina']} visitas/página (reparto {e['reparto_pct']} %) y crece"})
    if not acciones:
        acciones.append({"tipo": "cola", "motivo": "sin visitas reales todavía: siguiente tanda de fabrica/ideas_calculadoras.md"})

    return {"generado": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "dia": hoy.isoformat(),
            "regla": "Reparto proporcional a visitas por página publicada de cada estilo (suavizado con "
                     f"{K_SUAVIZADO} páginas a la tasa media), no a visitas totales.",
            "visitas_7d": total, "paginas_publicadas": len(publicadas), "estilos": estilos,
            "grupos": [{"grupo": e["estilo"][5:], "visitas_7d": e["visitas_7d"], "paginas": e["paginas"],
                        "visitas_por_pagina": e["visitas_por_pagina"], "reparto_pct": e["reparto_pct"],
                        "idiomas_hechos": sorted(grupos_idioma.get(e["estilo"][5:], []))}
                       for e in estilos if e["estilo"].startswith("calc:")],
            "paises": [{"pais": p, "visitas_7d": n, "idioma": IDIOMA_DE_PAIS.get(p, "otros")} for p, n in por_pais.most_common()],
            "idiomas": idiomas, "acciones": acciones}


def main() -> int:
    p = plan()
    SALIDA.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"plan_produccion: {p['visitas_7d']} visitas reales en 7 días, {len(p['paises'])} países; "
          f"siguiente: {p['acciones'][0]['tipo']} {p['acciones'][0].get('grupo', '')} {p['acciones'][0].get('idioma', '')}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
