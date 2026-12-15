#!/usr/bin/env python3
"""Prepara fabrica/panel_publicado/: el panel con el estado real incrustado y las copias de las páginas que se
pueden ver en la «vista de cliente», listo para publicarlo como artifact privado de claude.ai.
No publica nada por sí mismo.  Uso: .venv/bin/python scripts/panel_compartible.py
"""
import json
import re

POR_PARTE = 40
IFRAME_ORIG = "var fr=el('iframe',{title:'Vista de cliente de «'+p.titulo+'»',src:u.url,"
IFRAME_NUEVO = "var fr=el('iframe',{title:'Vista de cliente de «'+p.titulo+'»',src:/^paginas\\/parte\\d+\\.js#/.test(u.url)?'about:blank':u.url,"
APPEND_ORIG = "wrap.firstChild.appendChild(fr);der.appendChild(wrap);"
APPEND_NUEVO = APPEND_ORIG + "if(/^paginas\\/parte\\d+\\.js#/.test(u.url))__cargaParte(fr,u.url);"
CARGADOR = """<script>
/* Copia publicada: las páginas van empaquetadas en paginas/parteN.js (máx. 256 ficheros por artifact) */
var __partes={};
function __js(src){if(!__partes[src])__partes[src]=new Promise(function(ok,ko){var e=document.createElement('script');e.src=src;e.onload=ok;e.onerror=ko;document.head.appendChild(e)});return __partes[src];}
function __cargaParte(fr,ruta){var i=ruta.indexOf('#'),src=ruta.slice(0,i),slug=decodeURIComponent(ruta.slice(i+1));
 Promise.all([__js('paginas/estilos.js'),__js(src)]).then(function(){var h=(window.__P||{})[slug];
  fr.srcdoc=h?h.replace('<!--CSS-->','<style>'+(window.__CSS||'')+'</style>'):'<p style="font-family:sans-serif">No se ha podido cargar la página.</p>';})
 .catch(function(){fr.srcdoc='<p style="font-family:sans-serif">No se ha podido cargar la página.</p>';});}
</script>
"""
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
    partes, css, n_pag = [], None, 0
    (OUT / "paginas").mkdir()
    for p in est.get("piezas", []):
        r = (p.get("vista_previa") or {}).get("ruta")
        if not r:
            continue
        origen = (FAB / r).resolve()
        if RAIZ not in origen.parents or not origen.exists():
            p["vista_previa"]["ruta"] = None
            continue
        h = origen.read_text(encoding="utf-8")
        m = re.search(r"<style>(.*?)</style>", h, re.S)
        if m and (css is None or m.group(1) == css):
            css = m.group(1)
            h = h[:m.start()] + "<!--CSS-->" + h[m.end():]
        if n_pag % POR_PARTE == 0:
            partes.append({})
        slug = p.get("slug") or p["id"]
        partes[-1][slug] = h
        n_pag += 1
        p["vista_previa"]["ruta"] = f"paginas/parte{len(partes) - 1}.js#{slug}"

    def js(x):
        return json.dumps(x, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    (OUT / "paginas" / "estilos.js").write_text("window.__CSS=" + js(css or "") + ";", encoding="utf-8")
    for i, parte in enumerate(partes):
        (OUT / "paginas" / f"parte{i}.js").write_text("window.__P=window.__P||{};Object.assign(window.__P," + js(parte) + ");",
                                                      encoding="utf-8")
    (OUT / "demo").mkdir()
    shutil.copy2(FAB / "demo" / "ejemplo_cliente.html", OUT / "demo" / "ejemplo_cliente.html")
    html = (FAB / "index.html").read_text(encoding="utf-8")
    js_estado = "window.ESTADO_FABRICA = " + json.dumps(est, ensure_ascii=False).replace("<", "\\u003c") + ";"
    for a, b in ((IFRAME_ORIG, IFRAME_NUEVO), (APPEND_ORIG, APPEND_NUEVO)):
        if a not in html:
            raise SystemExit(f"panel_compartible: el panel ha cambiado y no encuentro «{a[:40]}…»; revisa el script")
        html = html.replace(a, b, 1)
    html = html.replace('<script src="estado.js"></script>', CARGADOR + "<script>\n" + js_estado + "\n</script>", 1)
    if "claude:search" not in html:
        html = re.sub(r"<title>[^<]*</title>", '<title>Mi fábrica de páginas</title>\n<meta name="claude:search" content="Panel visual de una fábrica de páginas web: camión de datos, cinta, robot inspector con semáforo, incineradora y motos de reparto en una escena isométrica oscura. Muestra páginas aprobadas, en espera y publicadas, con vista de cliente y un robot encargado al que se le puede preguntar.">', html, count=1)
    (OUT / "index.html").write_text(html, encoding="utf-8")
    print(f"{OUT.relative_to(RAIZ)}: index.html + {n_pag} páginas en {len(partes)} partes + ejemplo demo")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
