"""Turno automático de la fábrica en UN comando, sin IA: hace todo lo repetitivo y deja en una línea JSON lo único
que necesita a una IA (textos por redactar y la siguiente acción del plan). Así cada turno gasta el mínimo de tokens.

  .venv/bin/python scripts/turno.py [--sin-producir] [--sin-publicar]

Pasos: visitas (por página y país) → plan según rendimiento por página → integrar calculadoras nuevas terminadas →
producir (estaciones 1–7) → robot aprobador (segunda revisión independiente y OK en nombre del titular a las verdes) →
publicar lo aprobado → estado y panel → commit y push de los ficheros de la fábrica.
--sin-producir: no integra ni produce (cuando hay agentes trabajando en el repo y no hay que pisarles).
La salida final es una línea «RESUMEN {json}»: el panel solo hay que volver a publicarlo si "panel_cambiado" es true.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PY = str(RAIZ / ".venv" / "bin" / "python")
ENV = dict(os.environ, FABRICA_SIN_E2E="1")
HUELLA_PANEL = RAIZ / "fabrica" / ".huella_panel"
FICHEROS_FABRICA = ["fabrica/registro.json", "fabrica/trabajo", "fabrica/redaccion", "fabrica/cola_devuelta.json",
                    "fabrica/ia_uso.json", "fabrica/plan_produccion.json", "fabrica/aprobador_informe.json",
                    "fabrica/formulas_calculadoras.json", "fabrica/temas_manuales.json", "fabrica/nuevas/integradas",
                    "data/visitas.csv", "data/visitas_paises.csv", "data/ordenes.json", "data/aprobaciones.json",
                    "listas_para_publicar"]


def correr(*args, timeout=1800) -> str:
    r = subprocess.run([*args], cwd=RAIZ, env=ENV, capture_output=True, text=True, timeout=timeout)
    return (r.stdout + r.stderr).strip()


def ultima(texto: str) -> str:
    lineas = [x for x in texto.splitlines() if x.strip()]
    return lineas[-1] if lineas else ""


def huella_panel() -> str:
    h = hashlib.sha256()
    base = RAIZ / "fabrica" / "panel_publicado"
    for f in sorted(base.rglob("*")):
        if f.is_file():
            h.update(f.relative_to(base).as_posix().encode())
            # el panel lleva la hora de generación: se ignora para no republicar sin cambios reales
            h.update(b"".join(l for l in f.read_bytes().splitlines() if b"generado" not in l))
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--sin-producir", action="store_true")
    ap.add_argument("--sin-publicar", action="store_true")
    a = ap.parse_args()
    r = {}
    r["visitas"] = ultima(correr(PY, "scripts/leer_visitas.py"))
    r["plan"] = ultima(correr(PY, "scripts/plan_produccion.py"))
    plan = json.loads((RAIZ / "fabrica" / "plan_produccion.json").read_text(encoding="utf-8"))
    r["accion"] = plan["acciones"][0]
    r["paises"] = plan.get("paises", [])[:5]
    if not a.sin_producir:
        if list((RAIZ / "fabrica" / "nuevas").glob("*.json")):
            r["integradas"] = ultima(correr(PY, "scripts/integrar_nuevas.py"))
        salida = correr(PY, "fabrica/ejecutar.py", timeout=3600)
        r["robot_calidad"] = next((l.split("INFO", 1)[-1].strip() for l in reversed(salida.splitlines()) if "Robot:" in l), "")
        r["errores"] = [l for l in salida.splitlines() if "ERROR" in l][:5]
        r["aprobador"] = ultima(correr(PY, "fabrica/robot_aprobador.py"))
        if not a.sin_publicar and "aprobadas" in r["aprobador"] and not r["aprobador"].startswith("robot_aprobador: 0 "):
            pub = correr(PY, "scripts/publicar.py", "--sin-fabrica", timeout=3600)
            r["publicar"] = ultima(pub) if "FALLO" not in pub else "FALLO: " + ultima(pub)
    encargos = sorted(p.stem for p in (RAIZ / "fabrica" / "encargos").glob("*.md")
                      if not (RAIZ / "fabrica" / "redaccion" / p.name).exists())
    solo = json.loads((RAIZ / "fabrica" / "config.json").read_text(encoding="utf-8")).get("solo_categorias")
    if solo:  # decisión del titular (19/12/2026): solo calculadoras, nada de textos de vivienda
        sys.path.insert(0, str(RAIZ / "fabrica" / "lib"))
        from catalogo import catalogo
        cat = {t["slug"]: t.get("categoria") for t in catalogo().values()}
        encargos = [e for e in encargos if cat.get(e) in solo]
    r["textos_por_redactar"] = encargos
    r["esperan_titular"] = ultima(correr(PY, "fabrica/aprobar.py", "lista"))
    correr(PY, "fabrica/ejecutar.py", "--estado")
    correr(PY, "scripts/panel_compartible.py")
    h = huella_panel()
    r["panel_cambiado"] = not HUELLA_PANEL.exists() or HUELLA_PANEL.read_text() != h
    HUELLA_PANEL.write_text(h)
    r["ficheros_panel"] = sorted(p.relative_to(RAIZ / "fabrica" / "panel_publicado").as_posix()
                                 for p in (RAIZ / "fabrica" / "panel_publicado").rglob("*") if p.is_file())
    existentes = [f for f in FICHEROS_FABRICA if (RAIZ / f).exists()]
    subprocess.run(["git", "add", "-A", "--", *existentes], cwd=RAIZ, capture_output=True)
    if subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=RAIZ).returncode:
        subprocess.run(["git", "commit", "-qm", "Turno automático\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_015tKWxA2tNPwa5Nc4NWE6rg"], cwd=RAIZ, capture_output=True)
        for _ in range(4):
            if subprocess.run(["git", "push", "-q", "origin", "main"], cwd=RAIZ, capture_output=True).returncode == 0:
                break
    print("RESUMEN " + json.dumps(r, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
