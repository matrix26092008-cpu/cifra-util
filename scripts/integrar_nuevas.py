"""Integra las calculadoras nuevas que dejan los agentes en fabrica/nuevas/<id>.json.

Cada fichero trae {"formula": {...}, "tema": {...}, "dominios_nuevos": [...]}. Este script:
  - comprueba que existen el módulo Python y la carpeta de la calculadora, y que los casos de prueba dan el esperado;
  - añade la fórmula a fabrica/formulas_calculadoras.json y el tema a fabrica/temas_manuales.json (sin duplicar ids);
  - mueve el fichero a fabrica/nuevas/integradas/.
Uso: .venv/bin/python scripts/integrar_nuevas.py [id ...]   (sin ids: todos los de fabrica/nuevas/)
"""
import importlib.util
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAB = RAIZ / "fabrica"
NUEVAS = FAB / "nuevas"
REG = FAB / "formulas_calculadoras.json"
TEMAS = FAB / "temas_manuales.json"


def leer(p):
    return json.loads(p.read_text(encoding="utf-8"))


def escribir(p, d):
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def comprobar(f):
    mod = f["modulo"]
    ruta = FAB / "formulas" / f"{mod}.py"
    if not ruta.exists():
        return f"falta {ruta}"
    if not (FAB / "calculadoras" / f.get("calculadora", f["id"]) / "puro.js").exists():
        return "falta la carpeta de la calculadora"
    if len(f.get("casos_prueba", [])) < 5:
        return "menos de 5 casos de prueba"
    spec = importlib.util.spec_from_file_location(mod, ruta)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for c in f["casos_prueba"]:
        r = m.calcular(**c["entrada"])
        if r is None or abs(r - c["esperado"]) > 0.01:
            return f"caso {c['entrada']} da {r}, esperado {c['esperado']}"
    return None


def main(ids):
    ficheros = sorted(NUEVAS.glob("*.json"))
    if ids:
        ficheros = [p for p in ficheros if p.stem in ids]
    reg, temas = leer(REG), leer(TEMAS)
    ids_f = {x["id"] for x in reg["formulas"]}
    ids_t = {x["id"] for x in temas["temas"]}
    slugs = {x.get("slug") for x in temas["temas"]}
    hechas = 0
    for p in ficheros:
        d = leer(p)
        f, t = d["formula"], d["tema"]
        err = comprobar(f)
        if not err and (f["id"] in ids_f or t["id"] in ids_t or t["slug"] in slugs):
            err = "id o slug ya registrado"
        if err:
            print(f"NO integrada {p.stem}: {err}")
            continue
        for dom in d.get("dominios_nuevos", []):
            if dom not in reg["dominios_oficiales"]:
                reg["dominios_oficiales"].append(dom)
        reg["dominios_oficiales"].sort()
        reg["formulas"].append(f)
        temas["temas"].append(t)
        ids_f.add(f["id"]); ids_t.add(t["id"]); slugs.add(t["slug"])
        (NUEVAS / "integradas").mkdir(exist_ok=True)
        p.rename(NUEVAS / "integradas" / p.name)
        print(f"integrada {p.stem} ({t['slug']})")
        hechas += 1
    if hechas:
        escribir(REG, reg)
        escribir(TEMAS, temas)
    print(f"{hechas} calculadoras integradas")


if __name__ == "__main__":
    main(sys.argv[1:])
