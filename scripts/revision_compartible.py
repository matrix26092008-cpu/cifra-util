#!/usr/bin/env python3
"""Prepara fabrica/revision_publicada/: una página privada para que el titular revise, antes de dar su OK, las
páginas que esperan aprobación (modo «aprobacion»: «manual»). Lista cada página con su semáforo y la revisión
del robot, y la muestra tal como la verá el cliente. No publica nada por sí mismo: se sube como artifact privado
de claude.ai. Las decisiones se dan en el chat y se aplican con fabrica/aprobar.py.
Uso: .venv/bin/python scripts/revision_compartible.py
"""
import html
import json
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FAB = RAIZ / "fabrica"
OUT = FAB / "revision_publicada"
sys.path.insert(0, str(FAB / "lib"))
from fabrica_comun import Espacio, leer_json  # noqa: E402

CSS = """
:root{color-scheme:light dark;--f:#f6f5f1;--s:#fff;--t:#1d1d1b;--t2:#5c5b57;--b:#dedbd2;--v:#1f7a4d;--a:#a86200;--r:#b3261e}
@media (prefers-color-scheme:dark){:root{--f:#161615;--s:#201f1d;--t:#ecebe6;--t2:#a8a69f;--b:#3a3935;--v:#5cc28d;--a:#e6a23c;--r:#f2827a}}
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,sans-serif;background:var(--f);color:var(--t)}
header{padding:20px 24px 8px}h1{font-size:22px;margin:0 0 4px}p.sub{margin:0;color:var(--t2)}
.como{margin:12px 24px;padding:12px 14px;border:1px solid var(--b);border-radius:10px;background:var(--s)}
.como code{font-size:13px}
main{display:grid;grid-template-columns:minmax(260px,340px) 1fr;gap:16px;padding:8px 24px 24px;height:calc(100vh - 200px);min-height:520px}
ul{list-style:none;margin:0;padding:0;overflow:auto;border:1px solid var(--b);border-radius:10px;background:var(--s)}
li button{all:unset;display:block;width:100%;box-sizing:border-box;padding:10px 12px;border-bottom:1px solid var(--b);cursor:pointer}
li button:hover,li button[aria-current=true]{background:color-mix(in srgb,var(--v) 10%,transparent)}
li button:focus-visible{outline:2px solid var(--v);outline-offset:-2px}
.t{font-weight:600}.s{font-size:13px;color:var(--t2)}
.sem{display:inline-block;font-size:12px;font-weight:700;padding:1px 7px;border-radius:99px;margin-right:6px}
.verde{color:var(--v);border:1px solid var(--v)}.ambar{color:var(--a);border:1px solid var(--a)}
section{display:flex;flex-direction:column;gap:8px;min-width:0}
.checks{display:flex;flex-wrap:wrap;gap:6px;font-size:13px}.checks span{padding:2px 8px;border-radius:6px;border:1px solid var(--b)}
.checks .ok::before{content:"✓ ";color:var(--v)}.checks .duda::before{content:"? ";color:var(--a)}.checks .fallo::before{content:"✗ ";color:var(--r)}
iframe{flex:1;width:100%;border:1px solid var(--b);border-radius:10px;background:#fff}
@media (max-width:760px){main{grid-template-columns:1fr;height:auto}ul{max-height:260px}iframe{height:75vh}}
"""


def main() -> int:
    esp = Espacio(None)
    pend = []
    for lote in esp.lotes():
        for p in esp.piezas(lote):
            if p.get("estado") == "aprobada" and p.get("semaforo") in ("verde", "ambar"):
                d = esp.trabajo / lote / p["id"]
                if (d / "index.html").exists():
                    pend.append((p, d))
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "paginas").mkdir(parents=True)
    items = []
    for p, d in pend:
        shutil.copy2(d / "index.html", OUT / "paginas" / f"{p['slug']}.html")
        cal = leer_json(d / "calidad.json", {}) or {}
        items.append({"slug": p["slug"], "titulo": p.get("titulo", ""), "semaforo": p["semaforo"],
                      "categoria": p.get("categoria", ""),
                      "checks": [{"n": c.get("nombre", c.get("id")), "r": c.get("resultado")} for c in cal.get("lista", [])],
                      "cifras": cal.get("cifras_verificadas"), "similitud": (cal.get("similitud_maxima") or {}).get("valor")})
    datos = json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")
    n = len(items)
    pagina = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Páginas que esperan tu OK</title>
<meta name="claude:search" content="Revisión de páginas web pendientes de aprobación: lista con semáforo del robot de calidad y vista previa de cada página tal como la verá el visitante.">
<style>{CSS}</style></head><body>
<header><h1>Páginas que esperan tu OK</h1>
<p class="sub">{n} páginas producidas y revisadas por el robot. Ninguna está publicada todavía.</p></header>
<div class="como">Mira cada página y dime en el chat qué hago: <strong>«OK a todas»</strong>, <strong>«OK a todas menos X»</strong>,
<strong>«rechaza X porque…»</strong> o <strong>«cambios en X: …»</strong>. Con tu OK las publico; lo que rechaces vuelve a la fábrica con tu comentario.</div>
<main><ul id="lista"></ul><section><div class="checks" id="checks"></div>
<iframe id="vista" title="Vista previa de la página" sandbox="allow-scripts allow-same-origin"></iframe></section></main>
<script>
var D={datos};
var L=document.getElementById('lista'),V=document.getElementById('vista'),C=document.getElementById('checks');
function esc(s){{return String(s).replace(/[&<>"]/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}}[c]}})}}
function ver(i){{var d=D[i];V.src='paginas/'+encodeURIComponent(d.slug)+'.html';
 C.innerHTML=d.checks.map(function(c){{return '<span class="'+esc(c.r)+'">'+esc(c.n)+'</span>'}}).join('')
  +(d.cifras?'<span class="ok">'+d.cifras.ok+' de '+d.cifras.total+' cifras iguales a las oficiales</span>':'')
  +(d.similitud!=null?'<span class="ok">parecido máx. con otra página: '+Math.round(d.similitud*100)+' %</span>':'');
 Array.prototype.forEach.call(L.querySelectorAll('button'),function(b,j){{b.setAttribute('aria-current',j===i)}});}}
D.forEach(function(d,i){{var li=document.createElement('li'),b=document.createElement('button');
 b.innerHTML='<div class="t">'+esc(d.titulo)+'</div><div class="s"><span class="sem '+esc(d.semaforo)+'">'+esc(d.semaforo.toUpperCase())+'</span>'+esc(d.slug)+'</div>';
 b.onclick=function(){{ver(i)}};li.appendChild(b);L.appendChild(li)}});
if(D.length)ver(0);else C.textContent='No hay ninguna página esperando tu OK.';
</script></body></html>
"""
    (OUT / "index.html").write_text(pagina, encoding="utf-8")
    print(f"{OUT.relative_to(RAIZ)}: {n} páginas para revisar")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
