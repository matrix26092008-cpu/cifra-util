#!/usr/bin/env python3
"""Prepara fabrica/revision_publicada/: una página privada para que el titular revise, antes de dar su OK, las
páginas que esperan aprobación (modo «aprobacion»: «manual»). Lista cada página con su semáforo y la revisión
del robot, y la muestra tal como la verá el cliente. No publica nada por sí mismo: se sube como artifact privado
de claude.ai. Las decisiones se dan en el chat y se aplican con fabrica/aprobar.py.
Uso: .venv/bin/python scripts/revision_compartible.py
"""
import html
import json
import re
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
.vcab{display:flex;align-items:center;gap:8px;flex-wrap:wrap}.vcab .checks{flex:1}
.btn.ver{display:inline-flex;align-items:center;gap:6px;border:0;color:#fff;background:linear-gradient(180deg,#3b82f6,#2563eb);box-shadow:0 2px 10px rgba(37,99,235,.35)}
.btn.ver svg{width:16px;height:16px}
.ojo{all:unset;display:flex;align-items:center;padding:0 12px;cursor:pointer;color:var(--t2)}.ojo:hover{color:#3b82f6}.ojo:focus-visible{outline:2px solid #3b82f6;outline-offset:-2px}
.ojo svg{width:18px;height:18px}
#visor{position:fixed;inset:0;z-index:50;background:#0b0b0c;display:none;flex-direction:column}
#visor.abierto{display:flex}
#visor .vbar{display:flex;align-items:center;gap:10px;padding:10px 14px;background:#141414;border-bottom:1px solid #262626;color:#eee;font-size:14px}
#visor .vbar .vt{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#visor .url{font:12px ui-monospace,monospace;color:#9a9a9a;background:#0b0b0c;border:1px solid #262626;border-radius:6px;padding:4px 8px;max-width:40%;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#visor .seg{display:flex;border:1px solid #333;border-radius:8px;overflow:hidden}
#visor .seg button{all:unset;padding:6px 12px;cursor:pointer;color:#ccc}#visor .seg button[aria-pressed=true]{background:#ff6a1a;color:#fff}
#visor .seg button:focus-visible{outline:2px solid #ff8a3d;outline-offset:-2px}
#visor .vbar .btn{padding:7px 12px}
#visor .lienzo{flex:1;display:flex;justify-content:center;overflow:auto;padding:0}
#visor iframe{border:0;border-radius:0;width:100%;height:100%;background:#fff}
#visor.movil .lienzo{padding:18px}#visor.movil iframe{flex:none;width:390px;height:844px;max-height:calc(100vh - 100px);border-radius:28px;border:10px solid #222;box-shadow:0 10px 40px rgba(0,0,0,.6)}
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
<main><ul id="lista"></ul><section><div class="vcab"><div class="checks" id="checks"></div>
<button class="btn ver" id="btnVer" title="Ver la página a pantalla completa, como un visitante">@@OJO@@ Visualizar web</button></div>
<iframe id="vista" title="Vista previa de la página" sandbox="allow-scripts allow-same-origin"></iframe></section></main>
<div id="visor" role="dialog" aria-modal="true" aria-labelledby="visorT">
 <div class="vbar"><span class="vt" id="visorT">—</span><span class="url" id="visorU"></span>
  <div class="seg" role="group" aria-label="Dispositivo"><button type="button" id="dOrd" aria-pressed="true">Ordenador</button><button type="button" id="dMov" aria-pressed="false">Móvil</button></div>
  <button class="btn" id="vAnt" aria-label="Página anterior">‹</button><button class="btn" id="vSig" aria-label="Página siguiente">›</button>
  <button class="btn" id="vCerrar">Cerrar (Esc)</button></div>
 <div class="lienzo"><iframe id="visorF" title="Página a pantalla completa" sandbox="allow-scripts allow-same-origin"></iframe></div>
</div>
<dialog id="conf" aria-labelledby="confT"><h2 id="confT">¿Publicar?</h2><p id="confP"></p><ul id="confL"></ul>
<div class="acc"><button class="btn" id="confNo">Cancelar</button><button class="btn pri" id="confSi">Sí, publicar</button></div></dialog>
<script>
var D=@@DATOS@@, LOTE="@@LOTE@@", GEN="@@GEN@@";
var OJO='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>';
var L=document.getElementById('lista'),V=document.getElementById('vista'),C=document.getElementById('checks');
var sel=new Set(), enviando=false, pendiente=null, actual=0, BASE="@@BASE@@";
function esc(s){return String(s).replace(/[&<>"']/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]})}
var cargadas={};
function cargar(src){if(!cargadas[src])cargadas[src]=new Promise(function(ok,ko){var e=document.createElement('script');e.src=src;e.onload=ok;e.onerror=ko;document.head.appendChild(e)});return cargadas[src];}
function mostrar(fr,d){Promise.all([cargar('paginas/estilos.js'),cargar('paginas/parte'+d.parte+'.js')]).then(function(){
 var h=(window.__P||{})[d.slug];if(!h){fr.srcdoc='<p>No se ha podido cargar la página.</p>';return;}
 fr.srcdoc=h.replace('<!--CSS-->','<style>'+(window.__CSS||'')+'</style>');}).catch(function(){fr.srcdoc='<p style="font-family:sans-serif">No se ha podido cargar la página.</p>'});}
function ver(i){actual=i;var d=D[i];mostrar(V,d);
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
 b.onclick=function(){ver(i)};var o=document.createElement('button');o.className='ojo';o.innerHTML=OJO;
 o.setAttribute('aria-label','Visualizar web: '+d.titulo);o.title='Visualizar web';o.onclick=function(){ver(i);abrirVisor(i)};
 li.appendChild(lb);li.appendChild(b);li.appendChild(o);L.appendChild(li)});
var VZ=document.getElementById('visor'),VF=document.getElementById('visorF'),volver=null;
function abrirVisor(i){actual=i;var d=D[i];volver=document.activeElement;mostrar(VF,d);
 document.getElementById('visorT').textContent=d.titulo+'  ·  '+(i+1)+' de '+D.length;
 document.getElementById('visorU').textContent=BASE+'/'+(d.categoria||'vivienda')+'/'+d.slug+'/';
 VZ.classList.add('abierto');document.getElementById('vCerrar').focus();}
function cerrarVisor(){VZ.classList.remove('abierto');VF.srcdoc='';if(volver)volver.focus();}
function disp(m){VZ.classList.toggle('movil',m);document.getElementById('dMov').setAttribute('aria-pressed',m);document.getElementById('dOrd').setAttribute('aria-pressed',!m);}
document.getElementById('btnVer').onclick=function(){if(D.length)abrirVisor(actual)};
document.getElementById('vCerrar').onclick=cerrarVisor;
document.getElementById('dOrd').onclick=function(){disp(false)};document.getElementById('dMov').onclick=function(){disp(true)};
document.getElementById('vAnt').onclick=function(){var i=(actual-1+D.length)%D.length;ver(i);abrirVisor(i)};
document.getElementById('vSig').onclick=function(){var i=(actual+1)%D.length;ver(i);abrirVisor(i)};
document.addEventListener('keydown',function(e){if(!VZ.classList.contains('abierto'))return;
 if(e.key==='Escape'){e.preventDefault();cerrarVisor()}else if(e.key==='ArrowRight')document.getElementById('vSig').click();else if(e.key==='ArrowLeft')document.getElementById('vAnt').click();});
document.getElementById('todas').onchange=function(e){sel=new Set(e.target.checked?D.map(function(d){return d.slug}):[]);
 L.querySelectorAll('input[type=checkbox]').forEach(function(c){c.checked=e.target.checked});pintar()};
function bytes(t){return new TextEncoder().encode(t).length}
function texto(slugs){var cab=' (lista generada '+GEN+', '+D.length+' en la lista)';
 if(slugs.length===D.length)return 'PUBLICAR TODAS: '+slugs.length+' páginas'+cab;
 var t='PUBLICAR SELECCIONADAS: '+slugs.length+' páginas'+cab+': '+slugs.join(', ');if(bytes(t)<=3900)return t;
 var resto=D.map(function(d){return d.slug}).filter(function(s){return slugs.indexOf(s)<0});
 t='PUBLICAR TODAS MENOS '+resto.length+': '+slugs.length+' páginas'+cab+'. Excluidas: '+resto.join(', ');return bytes(t)<=3900?t:null;}
function aviso(cls,html){var e=document.getElementById('estado');e.className='estado '+cls;e.innerHTML=html;}
function pedir(slugs,btn){if(!slugs.length)return;pendiente={slugs:slugs,btn:btn};
 document.getElementById('confT').textContent=slugs.length===D.length?'¿Publicar las '+slugs.length+' páginas?':'¿Publicar '+slugs.length+(slugs.length===1?' página?':' páginas?');
 document.getElementById('confP').textContent='Saldrán a la web en cuanto las procese (unos minutos). Esto no se deshace desde aquí.';
 var ul=document.getElementById('confL');ul.innerHTML='';slugs.forEach(function(s){var d=D.find(function(x){return x.slug===s});var li=document.createElement('li');li.textContent=d?d.titulo:s;ul.appendChild(li)});
 document.getElementById('conf').showModal();}
document.getElementById('confNo').onclick=function(){document.getElementById('conf').close();pendiente=null};
document.getElementById('confSi').onclick=async function(){var p=pendiente;document.getElementById('conf').close();if(!p)return;
 var txt=texto(p.slugs);
 if(!txt){aviso('error','<strong>No se ha enviado.</strong> Son demasiadas páginas sueltas para un solo aviso: usa «Publicar todas» o marca menos (hasta unas 90).');return;}
 enviando=true;pintar();aviso('ok','Enviando…');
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


OJO_SVG = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" '
           'stroke-linejoin="round" aria-hidden="true"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/>'
           '<circle cx="12" cy="12" r="3"/></svg>')


def base_url() -> str:
    try:
        return json.loads((RAIZ / "web" / "plantilla" / "config.json").read_text(encoding="utf-8")).get("url_base", "").rstrip("/")
    except (OSError, ValueError):
        return ""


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
    # Las páginas van empaquetadas en pocos ficheros (paginas/parteN.js) con la hoja de estilos común aparte:
    # así el artifact tiene ~10 ficheros aunque haya cientos de páginas (límite de 256 por publicación).
    items, partes, css = [], [], None
    POR_PARTE = 40
    for k, (p, d) in enumerate(pend):
        h = (d / "index.html").read_text(encoding="utf-8")
        m = re.search(r"<style>(.*?)</style>", h, re.S)
        if m and (css is None or m.group(1) == css):
            css = m.group(1)
            h = h[:m.start()] + "<!--CSS-->" + h[m.end():]
        if k % POR_PARTE == 0:
            partes.append({})
        partes[-1][p["slug"]] = h
        cal = leer_json(d / "calidad.json", {}) or {}
        items.append({"slug": p["slug"], "parte": len(partes) - 1, "titulo": p.get("titulo", ""), "semaforo": p["semaforo"],
                      "categoria": p.get("categoria", ""),
                      "checks": [{"n": c.get("nombre", c.get("id")), "r": c.get("resultado")} for c in cal.get("lista", [])],
                      "cifras": cal.get("cifras_verificadas"), "similitud": (cal.get("similitud_maxima") or {}).get("valor")})
    def js(x):
        return json.dumps(x, ensure_ascii=False).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    (OUT / "paginas" / "estilos.js").write_text("window.__CSS=" + js(css or "") + ";", encoding="utf-8")
    for i, parte in enumerate(partes):
        (OUT / "paginas" / f"parte{i}.js").write_text("window.__P=window.__P||{};Object.assign(window.__P," + js(parte) + ");",
                                                      encoding="utf-8")
    datos = json.dumps(items, ensure_ascii=False).replace("<", "\\u003c")
    n = len(items)
    generado = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    (OUT / "lista.json").write_text(json.dumps({"generado": generado, "slugs": [p["slug"] for p, _ in pend]}, ensure_ascii=False), encoding="utf-8")
    lote_ref = max((p.get("lote") or p["id"].rsplit("-", 1)[0] for p, _ in pend), default="")
    pagina = (PLANTILLA.replace("@@CSS@@", CSS).replace("@@N@@", str(n)).replace("@@DATOS@@", datos)
              .replace("@@LOTE@@", html.escape(lote_ref)).replace("@@GEN@@", generado).replace("@@OJO@@", OJO_SVG)
              .replace("@@BASE@@", html.escape(base_url())))
    (OUT / "index.html").write_text(pagina, encoding="utf-8")
    print(f"{OUT.relative_to(RAIZ)}: {n} páginas para revisar")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
