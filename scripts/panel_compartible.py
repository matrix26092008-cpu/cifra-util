#!/usr/bin/env python3
"""Prepara fabrica/panel_publicado/: el panel con el estado real incrustado y las copias de las páginas que se
pueden ver en la «vista de cliente», listo para publicarlo como artifact privado de claude.ai.
No publica nada por sí mismo.  Uso: .venv/bin/python scripts/panel_compartible.py
"""
import json
import re
import shutil
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAB = RAIZ / "fabrica"
OUT = FAB / "panel_publicado"


def main() -> int:
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    est = json.loads((FAB / "estado.json").read_text(encoding="utf-8"))
    copias = {}
    for p in est.get("piezas", []):
        r = (p.get("vista_previa") or {}).get("ruta")
        if not r:
            continue
        origen = (FAB / r).resolve()
        if RAIZ not in origen.parents or not origen.exists():
            p["vista_previa"]["ruta"] = None
            continue
        dest = "paginas/" + (p.get("slug") or p["id"]) + ".html"
        copias[dest] = origen
        p["vista_previa"]["ruta"] = dest
    for dest, origen in copias.items():
        (OUT / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(origen, OUT / dest)
    (OUT / "demo").mkdir()
    shutil.copy2(FAB / "demo" / "ejemplo_cliente.html", OUT / "demo" / "ejemplo_cliente.html")
    html = (FAB / "index.html").read_text(encoding="utf-8")
    js = "window.ESTADO_FABRICA = " + json.dumps(est, ensure_ascii=False).replace("<", "\\u003c") + ";"
    html = html.replace('<script src="estado.js"></script>', "<script>\n" + js + "\n</script>", 1)
    if "claude:search" not in html:
        html = re.sub(r"<title>[^<]*</title>", '<title>Mi fábrica de páginas</title>\n<meta name="claude:search" content="Panel visual de una fábrica de páginas web: camión de datos, cinta, robot inspector con semáforo, incineradora y motos de reparto en una escena isométrica oscura. Muestra páginas aprobadas, en espera y publicadas, con vista de cliente y un robot encargado al que se le puede preguntar.">', html, count=1)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"{OUT.relative_to(RAIZ)}: index.html + {len(copias)} páginas + ejemplo demo")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
