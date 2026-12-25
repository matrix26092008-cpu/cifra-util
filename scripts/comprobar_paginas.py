"""Comprueba en medio minuto todas las calculadoras con texto, con los mismos controles que
tests/test_calculadoras.py, y dice TODAS las que fallan y por qué. Se pasa antes del control de calidad porque
allí un solo fallo deja en rojo el lote entero. Uso: comprobar_paginas.py [fichero_con_slugs]"""
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor
os.environ["FABRICA_SIN_E2E"]="1"; RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
sys.path.insert(0, RAIZ)
import tests.test_calculadoras as T
cfg=json.loads((T.FAB/"config.json").read_text())["calidad"]
def v(t):
    r=[]; h1=[None]
    try:
        html,f,meta=T.pagina_de(t); loc=t.get("idioma") or "es"
        txt=" ".join([meta["titulo"],meta.get("descripcion",""),meta["entradilla"],T.E5.texto_plano(T.E5.leer_redaccion(T.FAB/"redaccion"/f"{t['slug']}.md")[1])])
        r+=T.E6.c_cifras(txt,T.calc.cifras_citables(f),cfg,loc)+T.E6.c_seo(html,meta,T.R_ROBOT,loc,T.E6._alternos(t))+T.calc.probar_js(html,f)+T.E6.c_nota_metodo(html,cfg,f,loc)+T.E6.c_aviso(html,cfg,loc)+T.E6.c_fuente_calc(html,f,{},loc)+T.E6.c_fecha_calc(html,f,{},loc)+T.E6.c_html_seguro(html)
        r+=[f"apartado sin contenido: {x}" for x in re.findall(r"<h3>([^<]*)</h3>\s*(?=<h[23]|</section|</div|</article)", html)]
        if re.search(r"\bundefined\b|\bNaN\b", txt): r.append("palabra undefined/NaN en el texto (el robot la rechaza)")
        h1[0]=T.E5.leer_redaccion(T.FAB/"redaccion"/f"{t['slug']}.md")[0].get("h1") or meta["titulo"]
    except Exception as e: r.append(f"{type(e).__name__}: {e}")
    return t["slug"],r,h1[0]
CONOCIDAS = {"calculadora-ahorro-cambio-tarifa-luz"}  # ya rechazada por el robot y sin publicar: se avisa, no frena el lote


def main():
    solo = set(open(sys.argv[1]).read().split()) if len(sys.argv) > 1 else None
    todos = [t for t in T.TEMAS.values() if t["categoria"] == "calculadoras" and (T.FAB / "redaccion" / f"{t['slug']}.md").exists()]
    if solo:
        todos = [t for t in todos if t["slug"] in solo]
    malas, vistos = set(), {}
    with ProcessPoolExecutor(4) as ex:
        for slug, fallos, h1 in ex.map(v, todos, chunksize=4):
            clave = T.E6.normaliza(h1 or slug)
            if clave in vistos:
                fallos.append(f"título idéntico al de {vistos[clave]}")
            vistos[clave] = slug
            if fallos:
                print(slug, fallos[:3])
                malas.add(slug)
    print(len(todos), "comprobadas,", len(malas), "con fallos")
    return 1 if malas - CONOCIDAS else 0


if __name__ == "__main__":
    sys.exit(main())
