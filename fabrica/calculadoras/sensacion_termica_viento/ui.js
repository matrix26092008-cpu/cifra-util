(function(){
  var ids=['temperatura','viento'],voz=null,UT=CFG.unidad_t||'c',UV=CFG.unidad_v||'kmh';
  function un(x){return x==='f'?'°F':'°C';}
  function uv(x){return x==='mph'?'mph':'km/h';}
  function rangoT(){var c=conf('temperatura_'+UT),n=$('c-temperatura'),s=$('s-temperatura');n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango||1;}
  function rangoV(){var c=conf('viento_'+UV),n=$('c-viento'),s=$('s-viento');n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango||1;}
  CFG.campos.temperatura=conf('temperatura_'+UT);CFG.campos.viento=conf('viento_'+UV);
  [['ut',UT],['uv',UV]].forEach(function(p){var r=document.querySelector('input[name="'+p[0]+'"][value="'+p[1]+'"]');if(r)r.checked=true;});
  ids.forEach(iniciarCampo);parametrosUrl(ids,['ut','uv']);
  var ra=document.querySelector('input[name="ut"]:checked'),rb=document.querySelector('input[name="uv"]:checked');UT=ra?ra.value:UT;UV=rb?rb.value:UV;
  $('u-temperatura').textContent=un(UT);$('u-viento').textContent=uv(UV);rangoT();rangoV();ids.forEach(sincronizar);
    /* Gráfico de línea SVG propio: pts [{x,y}], ref = y de la línea discontinua (o null), mk = punto marcado {x,y}, xt = marcas del eje x */
  function trazar(cont,pts,ref,mk,xt,xlab,ylab,aria,leerFn){
    var W=640,H=250,ml=50,mr=16,mt=14,mb=44,ys=pts.map(function(p){return p.y;});
    if(ref!==null)ys.push(ref);
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys),span=(hi-lo)||1,paso=span>80?20:span>40?10:span>16?5:span>8?2:1;
    lo=Math.floor(lo/paso)*paso;hi=Math.ceil(hi/paso)*paso;if(hi===lo)hi=lo+paso;
    var x0=pts[0].x,x1=pts[pts.length-1].x;
    function X(v){return ml+(W-ml-mr)*(v-x0)/(x1-x0);}
    function Y(v){return mt+(H-mt-mb)*(1-(v-lo)/(hi-lo));}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(aria)+'">',v,i;
    for(v=lo;v<=hi+1e-9;v+=paso)s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-8)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+fmt(v,0)+'</text>';
    xt.forEach(function(t){s+='<text class="cx-txt" x="'+X(t).toFixed(1)+'" y="'+(H-mb+16)+'" text-anchor="middle">'+fmt(t,0)+'</text>';});
    s+='<text class="cx-txt" x="'+((ml+W-mr)/2)+'" y="'+(H-6)+'" text-anchor="middle">'+escapar(xlab)+'</text><text class="cx-txt" x="4" y="'+(mt-2)+'">'+escapar(ylab)+'</text>';
    if(ref!==null)s+='<line class="cx-lb" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(ref).toFixed(1)+'" y2="'+Y(ref).toFixed(1)+'"/>';
    var d='';pts.forEach(function(p,k){d+=(k?'L':'M')+X(p.x).toFixed(1)+' '+Y(p.y).toFixed(1);});
    s+='<path class="cx-la" d="'+d+'"/>';
    if(mk)s+='<circle cx="'+X(mk.x).toFixed(1)+'" cy="'+Y(mk.y).toFixed(1)+'" r="6" class="cx-a" stroke="var(--cx-fondo)" stroke-width="2"/>';
    s+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    cont.innerHTML=s+'<p class="cx-ayuda cx-leer" aria-hidden="true" data-defecto=""></p>';
    interactivo(cont,W,pts.length,function(k){return X(pts[k].x);},function(k){return {x:X(pts[k].x),texto:leerFn(pts[k])};});
  }
  function ent(t,v){var o={};o[UT==='f'?'temperatura_f':'temperatura']=t;o[UV==='mph'?'viento_mph':'viento']=v;return o;}
  function pintar(){
    var t=$('c-temperatura').value,v=$('c-viento').value,d=detalle(ent(t,v));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var otra=UT==='f'?'c':'f',ta=UT==='f'?d.temperatura_f:d.temperatura_c,va=UV==='mph'?d.viento_mph:d.viento_kmh;
    $('r-sens').innerHTML=fmt(d.sensacion,1)+'<small>'+un(UT)+'</small>';
    $('r-nota').textContent=T('nota_cifra',{t:fmt(ta,1)+' '+un(UT),v:fmt(va,1)+' '+uv(UV)});
    $('r-aire').textContent=fmt(ta,1)+' '+un(UT);
    $('r-dif').textContent=(d.diferencia>0?'+':'')+fmt(d.diferencia,1)+' '+un(UT);
    $('r-etq-otra').textContent=T('res_en',{u:un(otra)});
    $('r-otra').textContent=fmt(otra==='f'?d.sensacion_f:d.sensacion_c,1)+' '+un(otra);
    var ov=UV==='mph'?'kmh':'mph';
    $('r-etq-viento').textContent=T('res_viento_en',{u:uv(ov)});
    $('r-viento').textContent=fmt(ov==='mph'?d.viento_mph:d.viento_kmh,1)+' '+uv(ov);
    var pts=[],x,xmax=UV==='mph'?50:80,xmin=UV==='mph'?3.5:6,paso=UV==='mph'?1.5:2;
    for(x=xmin;x<=xmax+1e-9;x+=paso){var q=detalle(ent(t,x));if(!q.error)pts.push({x:x,y:q.sensacion});}
    var marca=(va>=xmin&&va<=xmax)?{x:va,y:d.sensacion}:null;
    trazar($('g-curva'),pts,ta,marca,UV==='mph'?[5,10,20,30,40,50]:[10,20,40,60,80],T('eje_x',{u:uv(UV)}),un(UT),T('aria_graf'),
      function(p){return T('leer',{v:fmt(p.x,1)+' '+uv(UV),s:fmt(p.y,1)+' '+un(UT)});});
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:fmt(d.sensacion,1)+' '+un(UT)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="ut"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===UT)return;var x=parseFloat($('c-temperatura').value);
    var w=isFinite(x)?(UT==='c'?x*1.8+32:(x-32)/1.8):NaN;
    UT=nueva;CFG.campos.temperatura=conf('temperatura_'+UT);rangoT();$('u-temperatura').textContent=un(UT);
    if(isFinite(w)){$('c-temperatura').value=Math.round(w*10)/10;sincronizar('temperatura');}
    pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="uv"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===UV)return;var x=parseFloat($('c-viento').value);
    var w=isFinite(x)?(UV==='kmh'?x/1.609344:x*1.609344):NaN;
    UV=nueva;CFG.campos.viento=conf('viento_'+UV);rangoV();$('u-viento').textContent=uv(UV);
    if(isFinite(w)){$('c-viento').value=Math.round(w*10)/10;sincronizar('viento');}
    pintar();});});
  iniciarCopiar(ids,['ut','uv']);pintar();
})();
