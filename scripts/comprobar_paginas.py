"""Comprueba en medio minuto todas las calculadoras por país con texto, con los mismos controles que
tests/test_calculadoras.py, y dice TODAS las que fallan y por qué. Se pasa antes del control de calidad porque
allí un solo fallo deja en rojo el lote entero. Uso: comprobar_paginas.py [fichero_con_slugs]"""
import json
import os
import sys
from concurrent.futures import ProcessPoolExecutor
os.environ["FABRICA_SIN_E2E"]="1"; RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(RAIZ)
sys.path.insert(0, RAIZ)
import tests.test_calculadoras as T
cfg=json.loads((T.FAB/"config.json").read_text())["calidad"]
def v(t):
    r=[]
    try:
        html,f,meta=T.pagina_de(t); loc=t.get("idioma") or "es"
        txt=" ".join([meta["titulo"],meta["entradilla"],T.E5.texto_plano(T.E5.leer_redaccion(T.FAB/"redaccion"/f"{t['slug']}.md")[1])])
        r+=T.E6.c_cifras(txt,T.calc.cifras_citables(f),cfg,loc)+T.E6.c_seo(html,meta,T.R_ROBOT,loc,T.E6._alternos(t))+T.calc.probar_js(html,f)+T.E6.c_nota_metodo(html,cfg,f,loc)+T.E6.c_aviso(html,cfg,loc)+T.E6.c_fuente_calc(html,f,{},loc)+T.E6.c_fecha_calc(html,f,{},loc)+T.E6.c_html_seguro(html)
    except Exception as e: r.append(f"{type(e).__name__}: {e}")
    return t["slug"],r
if __name__=="__main__":
    K=T.PaisesEIdiomas; todos=K.TEMAS_LOC_TEXTO
    s=set(open(sys.argv[1]).read().split()) if len(sys.argv)>1 else None
    todos=[t for t in todos if not s or t["slug"] in s]
    mal=0
    with ProcessPoolExecutor(4) as ex:
        for slug,r in ex.map(v,todos,chunksize=4):
            if r: mal+=1; print(slug,r[:3])
    print(len(todos),"comprobadas,",mal,"con fallos"); sys.exit(1 if mal else 0)
