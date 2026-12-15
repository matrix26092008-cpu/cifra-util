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
li{display:flex;align-items:stretch;border-bottom:1px solid var(--b)}li:last-child{border-bottom:0}
li label.sel{display:flex;align-items:center;padding:0 4px 0 12px;cursor:pointer}
li input[type=checkbox]{width:18px;height:18px;accent-color:#ff6a1a;cursor:pointer}
li button{border-bottom:0!important}
.barra{display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin:0 24px 8px;padding:10px 12px;border:1px solid var(--b);border-radius:10px;background:var(--s)}
.barra .cuenta{font-size:14px;color:var(--t2);margin-right:auto}
.btn{font:600 14px/1 system-ui,sans-serif;padding:10px 16px;border-radius:9px;border:1px solid var(--b);background:var(--s);color:var(--t);cursor:pointer}
.btn:hover:not(:disabled){border-color:#ff8a3d}.btn:focus-visible{outline:2px solid #ff8a3d;outline-offset:2px}
.btn:disabled{opacity:.45;cursor:not-allowed}
.btn.pri{border:0;color:#fff;background:linear-gradient(180deg,#ff8a3d,#ff5f0f);box-shadow:0 2px 10px rgba(255,106,26,.35)}
.btn.pri:hover:not(:disabled){filter:brightness(1.06)}
.btn.sec{color:#ff7a2a;border-color:#ff7a2a}
.estado{margin:0 24px 8px;padding:10px 12px;border-radius:10px;font-size:14px;display:none}
.estado.ok{display:block;background:color-mix(in srgb,var(--v) 14%,transparent);border:1px solid var(--v)}
.estado.error{display:block;background:color-mix(in srgb,var(--r) 12%,transparent);border:1px solid var(--r)}
.estado textarea{width:100%;margin-top:8px;font:13px ui-monospace,monospace;background:var(--f);color:var(--t);border:1px solid var(--b);border-radius:6px;padding:6px}
dialog{border:1px solid var(--b);border-radius:12px;background:var(--s);color:var(--t);max-width:460px;padding:18px 20px}
dialog::backdrop{background:rgba(0,0,0,.55)}dialog h2{margin:0 0 8px;font-size:18px}dialog ul{border:0;max-height:220px;background:none;font-size:13px;padding-left:18px;list-style:disc}
dialog .acc{display:flex;gap:8px;justify-content:flex-end;margin-top:14px}
@media (max-width:760px){main{grid-template-columns:1fr;height:auto}ul{max-height:260px}iframe{height:75vh}}
"""


PLANTILLA = """<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Páginas que esperan tu OK</title>
<meta name="claude:search" content="Revisión de páginas web pendientes de aprobación: lista con semáforo del robot de calidad, vista previa de cada página y botones para publicar las seleccionadas o todas.">
<style>@@CSS@@</style></head><body>
<header><h1>Páginas que esperan tu OK</h1>
<p class="sub">@@N@@ páginas producidas y revisadas por el robot. Ninguna está publicada todavía.</p></header>
<div class="como">Marca las que quieras y pulsa <strong>«Publicar seleccionadas»</strong>, o <strong>«Publicar todas»</strong> de golpe.
Me llega el aviso y las publico; te contesto en un comentario de esta página. Para rechazar una o pedir cambios, dímelo en el chat.</div>
<div class="barra" role="toolbar" aria-label="Publicación">
  <label class="sel"><input type="checkbox" id="todas"> Seleccionar todas</label>
  <span class="cuenta" id="cuenta" aria-live="polite">0 seleccionadas</span>
  <button class="btn pri" id="pubSel" disabled>Publicar seleccionadas</button>
  <button class="btn sec" id="pubTodas">Publicar todas (@@N@@)</button>
</div>
<div class="estado" id="estado" role="status" aria-live="polite"></div>
<main><ul id="lista"></ul><section><div class="checks" id="checks"></div>
<iframe id="vista" title="Vista previa de la página" sandbox="allow-scripts allow-same-origin"></iframe></section></main>
<dialog id="conf" aria-labelledby="confT"><h2 id="confT">¿Publicar?</h2><p id="confP"></p><ul id="confL"></ul>
<div class="acc"><button class="btn" id="confNo">Cancelar</button><button class="btn pri" id="confSi">Sí, publicar</button></div></dialog>
<script>
var D=@@DATOS@@, LOTE="@@LOTE@@";
var L=document.getElementById('lista'),V=document.getElementById('vista'),C=document.getElementById('checks');
var sel=new Set(), enviando=false, pendiente=null;
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
function ver(i){var d=D[i];V.src='paginas/'+encodeURIComponent(d.slug)+'.html';
 C.innerHTML=d.checks.map(function(c){return '<span class="'+esc(c.r)+'">'+esc(c.n)+'</span>'}).join('')
  +(d.cifras?'<span class="ok">'+d.cifras.ok+' de '+d.cifras.total+' cifras iguales a las oficiales</span>':'')
  +(d.similitud!=null?'<span class="ok">parecido máx. con otra página: '+Math.round(d.similitud*100)+' %</span>':'');
 Array.prototype.forEach.call(L.querySelectorAll('li > button'),function(b,j){b.setAttribute('aria-current',j===i)});}
function pintar(){var n=sel.size;document.getElementById('cuenta').textContent=n+(n===1?' seleccionada':' seleccionadas');
 var b=document.getElementById('pubSel');b.disabled=!n||enviando;b.textContent='Publicar seleccionadas'+(n?' ('+n+')':'');
 document.getElementById('pubTodas').disabled=!D.length||enviando;
 var t=document.getElementById('todas');t.checked=n&&n===D.length;t.indeterminate=n>0&&n<D.length;}
D.forEach(function(d,i){var li=document.createElement('li'),lb=document.createElement('label'),cb=document.createElement('input'),b=document.createElement('button');
 lb.className='sel';cb.type='checkbox';cb.setAttribute('aria-label','Seleccionar '+d.titulo);cb.dataset.slug=d.slug;
 cb.onchange=function(){cb.checked?sel.add(d.slug):sel.delete(d.slug);pintar()};lb.appendChild(cb);
 b.innerHTML='<div class="t">'+esc(d.titulo)+'</div><div class="s"><span class="sem '+esc(d.semaforo)+'">'+esc(d.semaforo.toUpperCase())+'</span>'+esc(d.slug)+'</div>';
 b.onclick=function(){ver(i)};li.appendChild(lb);li.appendChild(b);L.appendChild(li)});
document.getElementById('todas').onchange=function(e){sel=new Set(e.target.checked?D.map(function(d){return d.slug}):[]);
 L.querySelectorAll('input[type=checkbox]').forEach(function(c){c.checked=e.target.checked});pintar()};
function texto(slugs){var todas=slugs.length===D.length;
 return 'PUBLICAR '+(todas?'TODAS':'SELECCIONADAS')+' ('+slugs.length+' páginas, lote '+LOTE+'): '+slugs.join(', ');}
function aviso(cls,html){var e=document.getElementById('estado');e.className='estado '+cls;e.innerHTML=html;}
function pedir(slugs,btn){if(!slugs.length)return;pendiente={slugs:slugs,btn:btn};
 document.getElementById('confT').textContent=slugs.length===D.length?'¿Publicar las '+slugs.length+' páginas?':'¿Publicar '+slugs.length+(slugs.length===1?' página?':' páginas?');
 document.getElementById('confP').textContent='Saldrán a la web en cuanto las procese (unos minutos). Esto no se deshace desde aquí.';
 var ul=document.getElementById('confL');ul.innerHTML='';slugs.forEach(function(s){var d=D.find(function(x){return x.slug===s});var li=document.createElement('li');li.textContent=d?d.titulo:s;ul.appendChild(li)});
 document.getElementById('conf').showModal();}
document.getElementById('confNo').onclick=function(){document.getElementById('conf').close();pendiente=null};
document.getElementById('confSi').onclick=async function(){var p=pendiente;document.getElementById('conf').close();if(!p)return;
 var txt=texto(p.slugs);enviando=true;pintar();aviso('ok','Enviando…');
 try{var cm=window.claude&&await window.claude.use('comments');
  if(!cm)throw{code:'unavailable'};
  var puede=await cm.canSendToClaude();if(puede!=='available')throw{code:puede};
  var anchor=await cm.anchorFor(p.btn);await cm.sendToClaude({anchor:anchor,text:txt});
  aviso('ok','<strong>Hecho.</strong> Me ha llegado tu orden de publicar '+p.slugs.length+(p.slugs.length===1?' página':' páginas')+'. Las publico y te contesto en el comentario de esta página.');
 }catch(e){var c=(e&&e.code)||'';
  var porque=c==='consent_required'?'Tienes que permitir que la página comente en tu nombre (te lo pide la primera vez); vuelve a pulsar el botón.'
   :c==='no_session'?'Ahora mismo no hay una sesión de Claude que pueda recibirlo.'
   :'No he podido enviarlo desde la página ('+esc(c||'error')+').';
  aviso('error','<strong>No se ha enviado.</strong> '+porque+' Si no, copia esto y pégamelo en el chat:<textarea rows="3" readonly>'+esc(txt)+'</textarea>');}
 enviando=false;pintar();};
document.getElementById('pubSel').onclick=function(e){pedir(D.map(function(d){return d.slug}).filter(function(s){return sel.has(s)}),e.currentTarget)};
document.getElementById('pubTodas').onclick=function(e){pedir(D.map(function(d){return d.slug}),e.currentTarget)};
if(D.length)ver(0);else C.textContent='No hay ninguna página esperando tu OK.';
pintar();
</script></body></html>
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
    lote_ref = max((p.get("lote") or p["id"].rsplit("-", 1)[0] for p, _ in pend), default="")
    pagina = (PLANTILLA.replace("@@CSS@@", CSS).replace("@@N@@", str(n)).replace("@@DATOS@@", datos)
              .replace("@@LOTE@@", html.escape(lote_ref)))
    (OUT / "index.html").write_text(pagina, encoding="utf-8")
    print(f"{OUT.relative_to(RAIZ)}: {n} páginas para revisar")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
