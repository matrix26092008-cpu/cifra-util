(function(){
  var ids=['temperatura','humedad'],voz=null,UT=CFG.unidad_t||'c';
  function un(x){return x==='f'?'°F':'°C';}
  function rango(){var c=conf('temperatura_'+UT),n=$('c-temperatura'),s=$('s-temperatura');n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango||1;}
  CFG.campos.temperatura=conf('temperatura_'+UT);
  var r0=document.querySelector('input[name="ut"][value="'+UT+'"]');if(r0)r0.checked=true;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['ut']);
  var rad=document.querySelector('input[name="ut"]:checked');UT=rad?rad.value:UT;
  $('u-temperatura').textContent=un(UT);rango();ids.forEach(sincronizar);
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
  function ent(t,h){var o={humedad:h};o[UT==='f'?'temperatura_f':'temperatura']=t;return o;}
  function pintar(){
    var t=$('c-temperatura').value,h=$('c-humedad').value,d=detalle(ent(t,h));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var otra=UT==='f'?'c':'f';
    $('r-sens').innerHTML=fmt(d.sensacion,1)+'<small>'+un(UT)+'</small>';
    $('r-nota').textContent=T('nota_cifra',{t:fmt(UT==='f'?d.temperatura_f:d.temperatura_c,1)+' '+un(UT),h:fmt(+h,0)});
    $('r-aire').textContent=fmt(UT==='f'?d.temperatura_f:d.temperatura_c,1)+' '+un(UT);
    $('r-dif').textContent=(d.diferencia>0?'+':'')+fmt(d.diferencia,1)+' '+un(UT);
    $('r-etq-otra').textContent=T('res_en',{u:un(otra)});
    $('r-otra').textContent=fmt(otra==='f'?d.sensacion_f:d.sensacion_c,1)+' '+un(otra);
    $('r-metodo').textContent=T(d.metodo==='simple'?'metodo_simple':'metodo_regresion');
    $('r-fuera').classList.toggle('cx-oculto',d.aplica_tabla);
    var pts=[],x;for(x=0;x<=100;x+=2){var q=detalle(ent(t,x));if(!q.error)pts.push({x:x,y:q.sensacion});}
    trazar($('g-curva'),pts,UT==='f'?d.temperatura_f:d.temperatura_c,{x:+h,y:d.sensacion},[0,20,40,60,80,100],T('eje_x'),un(UT),T('aria_graf'),
      function(p){return T('leer',{h:fmt(p.x,0),s:fmt(p.y,1)+' '+un(UT)});});
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:fmt(d.sensacion,1)+' '+un(UT)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="ut"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===UT)return;var v=parseFloat($('c-temperatura').value);
    var w=isFinite(v)?(UT==='c'?v*1.8+32:(v-32)/1.8):NaN;
    UT=nueva;CFG.campos.temperatura=conf('temperatura_'+UT);rango();$('u-temperatura').textContent=un(UT);
    if(isFinite(w)){$('c-temperatura').value=Math.round(w*10)/10;sincronizar('temperatura');}
    pintar();});});
  iniciarCopiar(ids,['ut']);pintar();
})();
