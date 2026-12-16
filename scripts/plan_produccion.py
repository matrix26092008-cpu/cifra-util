"""Decide qué fabricar a partir de las visitas reales (data/visitas.csv y data/visitas_paises.csv).

Escribe fabrica/plan_produccion.json, que leen el turno horario y el panel:
  - grupos: calculadoras ordenadas por visitas de los últimos 7 días (y tendencia frente a los 7 anteriores);
  - idiomas: visitas por idioma del lector, deducido del país (ES/MX/AR… → es, US/GB… → en-us, DE/AT/CH → de…);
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
    **{p: "en-us" for p in "US GB IE CA AU NZ IN ZA PH NG SG".split()},
    **{p: "de" for p in "DE AT CH LI LU".split()},
    **{p: "fr" for p in "FR BE MC SN CI MA TN DZ".split()},
    **{p: "it" for p in "IT SM VA".split()},
}
IDIOMAS = ["es", "en-us", "de", "fr", "it"]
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


def plan(hoy: dt.date | None = None) -> dict:
    hoy = hoy or dt.datetime.now(dt.timezone.utc).date()
    rutas = mapa_rutas()
    temas = list(rutas.values())
    grupos_idioma = defaultdict(set)
    for t in temas:
        grupos_idioma[t.get("grupo") or t["formula"].split("__")[0]].add(t.get("idioma", "es"))

    def ventana(fecha: str) -> int | None:
        d = (hoy - dt.date.fromisoformat(fecha)).days
        return 0 if 0 <= d < 7 else 1 if 7 <= d < 14 else None

    vis = [Counter(), Counter()]
    total_rutas = Counter()
    for f in leer_csv(DATA / "visitas.csv"):
        f["ruta"] = f.get("url_o_slug") or f.get("ruta") or ""
        if (f["fecha"], f["ruta"]) in PRUEBAS:
            continue
        w = ventana(f["fecha"])
        n = int(f.get("visitas") or 0)
        t = rutas.get(f["ruta"])
        if w is not None and t:
            vis[w][t.get("grupo") or t["formula"].split("__")[0]] += n
        if w == 0:
            total_rutas[f["ruta"]] += n

    por_pais, por_idioma = Counter(), Counter()
    for f in leer_csv(DATA / "visitas_paises.csv"):
        if (f["fecha"], f["ruta"]) in PRUEBAS or ventana(f["fecha"]) != 0:
            continue
        n = int(f.get("visitas") or 0)
        por_pais[f["pais"]] += n
        por_idioma[IDIOMA_DE_PAIS.get(f["pais"], "otros")] += n

    grupos = [{"grupo": g, "visitas_7d": vis[0][g], "visitas_7d_antes": vis[1][g],
               "crece": vis[0][g] > vis[1][g], "idiomas_hechos": sorted(grupos_idioma.get(g, []))}
              for g in sorted(set(vis[0]) | set(vis[1]), key=lambda g: (-vis[0][g], g))]

    acciones = []
    lectores = [loc for loc, _ in por_idioma.most_common() if loc in IDIOMAS]
    for g in grupos:
        if not g["visitas_7d"]:
            continue
        for loc in lectores or ["en-us", "de", "fr", "it"]:
            if loc not in g["idiomas_hechos"]:
                acciones.append({"tipo": "variante", "grupo": g["grupo"], "idioma": loc,
                                 "motivo": f"{g['visitas_7d']} visitas en 7 días; hay lectores en {loc}" if lectores
                                 else f"{g['visitas_7d']} visitas en 7 días; aún no existe en {loc}"})
    for g in sorted((g for g in grupos if g["crece"]), key=lambda g: -(g["visitas_7d"] - g["visitas_7d_antes"]))[:3]:
        acciones.append({"tipo": "vecinas", "grupo": g["grupo"], "idioma": lectores[0] if lectores else "es",
                         "motivo": f"crece: {g['visitas_7d_antes']} → {g['visitas_7d']} visitas"})
    if not acciones:
        acciones.append({"tipo": "cola", "motivo": "sin visitas reales todavía: siguiente tanda de fabrica/ideas_calculadoras.md"})

    return {"generado": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "dia": hoy.isoformat(),
            "visitas_7d": sum(total_rutas.values()), "grupos": grupos,
            "paises": [{"pais": p, "visitas_7d": n, "idioma": IDIOMA_DE_PAIS.get(p, "otros")} for p, n in por_pais.most_common()],
            "idiomas": [{"idioma": i, "visitas_7d": n} for i, n in por_idioma.most_common()],
            "acciones": acciones}


def main() -> int:
    p = plan()
    SALIDA.write_text(json.dumps(p, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"plan_produccion: {p['visitas_7d']} visitas reales en 7 días, {len(p['paises'])} países; "
          f"siguiente: {p['acciones'][0]['tipo']} {p['acciones'][0].get('grupo', '')} {p['acciones'][0].get('idioma', '')}".rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
