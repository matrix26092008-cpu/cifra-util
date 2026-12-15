/* Ayudas de interfaz comunes a las calculadoras (sin red, sin cookies, sin fetch).
   Necesita las variables I18N (textos del idioma) y CFG (locale, moneda, campos, norma) que incrusta la página. */
function $(id){return document.getElementById(id);}
var _nf={};
function _formato(o){var k=JSON.stringify(o);return _nf[k]||(_nf[k]=new Intl.NumberFormat(CFG.locale,o));}
function fmt(x,d){d=d===undefined?0:d;return _formato({minimumFractionDigits:d,maximumFractionDigits:d}).format(x);}
function dinero(x,d){d=d===undefined?2:d;return _formato({style:'currency',currency:CFG.moneda,minimumFractionDigits:d,maximumFractionDigits:d}).format(x);}
function corto(x){return _formato({notation:'compact',maximumFractionDigits:1}).format(x);}
function pct(x,d){return fmt(x,d===undefined?1:d)+' %';}
function escapar(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function T(k,v){var s=(I18N.t&&I18N.t[k]!==undefined)?I18N.t[k]:(I18N.c&&I18N.c[k]!==undefined?I18N.c[k]:k);if(v)for(var n in v)s=s.split('{'+n+'}').join(v[n]);return s;}
function nodo(id){return $(id);}

/* Campos numéricos con deslizador sincronizado: #c-<id> (número) y #s-<id> (deslizador, opcional). Los rangos salen de CFG.campos. */
function conf(id){return (CFG.campos&&CFG.campos[id])||{};}
function pintarRango(s){var mn=+s.min,mx=+s.max,v=+s.value;s.style.setProperty('--cx-p',(mx>mn?Math.max(0,Math.min(100,(v-mn)/(mx-mn)*100)):0)+'%');}
function iniciarCampo(id){
  var n=$('c-'+id),s=$('s-'+id),c=conf(id);if(!n)return;
  if(c.min!==undefined)n.min=c.min;if(c.max!==undefined)n.max=c.max;n.step=c.step||'any';
  if(c.valor!==undefined&&n.value==='')n.value=c.valor;
  if(s){s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;s.value=n.value;pintarRango(s);}
}
function ligarCampo(id,alCambiar){
  var n=$('c-'+id),s=$('s-'+id);if(!n)return;
  n.addEventListener('input',function(){if(s){s.value=n.value;pintarRango(s);}alCambiar();});
  n.addEventListener('change',alCambiar);
  if(s)s.addEventListener('input',function(){n.value=s.value;pintarRango(s);alCambiar();});
}
function sincronizar(id){var n=$('c-'+id),s=$('s-'+id);if(n&&s){s.value=n.value;pintarRango(s);}}
function leerCampos(prefijo,ids){var e={};ids.forEach(function(k){var el=$(prefijo+k);if(el)e[k]=el.value;});return e;}
function escuchar(prefijo,ids,fn){ids.forEach(function(k){var el=$(prefijo+k);if(el){el.addEventListener('input',fn);el.addEventListener('change',fn);}});}

/* Errores: puro.js devuelve un código (el nombre del campo); el texto sale de I18N.err */
function mostrarError(cod){
  var er=$('c-error'),rs=$('c-res');
  if(cod){er.textContent=(I18N.err&&I18N.err[cod])||cod;er.classList.remove('cx-oculto');rs.classList.add('cx-oculto');}
  else{er.classList.add('cx-oculto');rs.classList.remove('cx-oculto');}
}

/* Enlace con tus datos: los parámetros van en la URL (?precio=...), se leen y se escriben solo en el navegador. */
function parametrosUrl(ids,radios){
  var p;try{p=new URLSearchParams(location.search);}catch(e){return;}
  ids.forEach(function(k){if(p.has(k)){var el=$('c-'+k);if(el){el.value=p.get(k);}}});
  (radios||[]).forEach(function(r){if(p.has(r)){var el=document.querySelector('input[name="'+r+'"][value="'+p.get(r)+'"]');if(el)el.checked=true;}});
}
function enlaceActual(ids,radios){
  var q=[];ids.forEach(function(k){var el=$('c-'+k);if(el&&el.value!=='')q.push(k+'='+encodeURIComponent(el.value));});
  (radios||[]).forEach(function(r){var el=document.querySelector('input[name="'+r+'"]:checked');if(el)q.push(r+'='+encodeURIComponent(el.value));});
  return location.origin+location.pathname+(q.length?'?'+q.join('&'):'');
}
function iniciarCopiar(ids,radios){
  var b=$('c-copiar'),est=$('c-copiado');if(!b)return;
  b.addEventListener('click',function(){
    var u=enlaceActual(ids,radios),ok=function(){est.textContent=T('enlace_copiado');setTimeout(function(){est.textContent='';},3500);};
    function respaldo(){var t=document.createElement('textarea');t.value=u;t.setAttribute('readonly','');t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();var r=false;try{r=document.execCommand('copy');}catch(e){}document.body.removeChild(t);if(r)ok();else est.textContent=u;}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,respaldo);}else respaldo();
  });
}

/* Gráficos SVG propios */
function escala(max){if(!(max>0))return {paso:1,tope:1};var paso=Math.pow(10,Math.floor(Math.log(max/4)/Math.LN10)),m=[1,2,2.5,5,10];for(var i=0;i<m.length;i++){if(max/(paso*m[i])<=5){paso*=m[i];break;}}return {paso:paso,tope:Math.ceil(max/paso-1e-9)*paso};}
function ejeY(W,H,ml,mr,mt,mb,tope,paso,Y){var h='';for(var v=0;v<=tope+1e-9;v+=paso){h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-8)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+corto(v)+'</text>';}return h;}
/* Lectura al pasar el ratón o al tocar: llama a cb(indice) que devuelve {x, texto}; mueve la guía vertical y escribe la lectura */
function interactivo(cont,svgW,n,xDe,cb){
  var svg=cont.querySelector('svg'),guia=cont.querySelector('.cx-guia'),leer=cont.querySelector('.cx-leer');if(!svg||!guia||!leer)return;
  function ir(ev){var r=svg.getBoundingClientRect(),x=(ev.clientX-r.left)/r.width*svgW,best=0,bd=1e9;for(var i=0;i<n;i++){var d=Math.abs(xDe(i)-x);if(d<bd){bd=d;best=i;}}
    var o=cb(best);guia.setAttribute('x1',o.x);guia.setAttribute('x2',o.x);guia.style.display='';leer.textContent=o.texto;}
  svg.addEventListener('pointermove',ir);svg.addEventListener('pointerdown',ir);
  svg.addEventListener('pointerleave',function(){guia.style.display='none';leer.textContent=leer.getAttribute('data-defecto')||'';});
}
