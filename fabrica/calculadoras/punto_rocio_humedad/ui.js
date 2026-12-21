(function(){
  var ids=['temperatura','humedad','rocio'],voz=null,UT=CFG.unidad_t||'c',MODO='rocio';
  function un(x){return x==='f'?'°F':'°C';}
  function rango(id){var c=conf(id+'_'+UT),n=$('c-'+id),s=$('s-'+id);n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango||1;}
  CFG.campos.temperatura=conf('temperatura_'+UT);CFG.campos.rocio=conf('rocio_'+UT);
  [['ut',UT],['modo',MODO]].forEach(function(p){var r=document.querySelector('input[name="'+p[0]+'"][value="'+p[1]+'"]');if(r)r.checked=true;});
  ids.forEach(iniciarCampo);parametrosUrl(ids,['ut','modo']);
  var ra=document.querySelector('input[name="ut"]:checked'),rm=document.querySelector('input[name="modo"]:checked');UT=ra?ra.value:UT;MODO=rm?rm.value:MODO;
  ['temperatura','rocio'].forEach(function(k){$('u-'+k).textContent=un(UT);rango(k);});ids.forEach(sincronizar);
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
  function visibilidad(){$('b-humedad').classList.toggle('cx-oculto',MODO!=='rocio');$('b-rocio').classList.toggle('cx-oculto',MODO!=='humedad');}
  function ent(t,h,r){var o={};o[UT==='f'?'temperatura_f':'temperatura']=t;if(MODO==='rocio')o.humedad=h;else o[UT==='f'?'rocio_f':'rocio']=r;return o;}
  function pintar(){
    visibilidad();
    var t=$('c-temperatura').value,h=$('c-humedad').value,r=$('c-rocio').value,d=detalle(ent(t,h,r));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var ta=UT==='f'?d.temperatura_f:d.temperatura_c,ro=UT==='f'?d.rocio_f:d.rocio_c;
    if(MODO==='rocio'){
      $('r-etq').textContent=T('res_rocio');$('r-cifra').innerHTML=fmt(ro,1)+'<small>'+un(UT)+'</small>';
      $('r-nota').textContent=T('nota_rocio',{t:fmt(ta,1)+' '+un(UT),h:fmt(d.humedad,0)});
      $('r-etq2').textContent=T('res_hum');$('r-v2').textContent=fmt(d.humedad,0)+' %';
    }else{
      $('r-etq').textContent=T('res_hum');$('r-cifra').innerHTML=fmt(d.humedad,1)+'<small>%</small>';
      $('r-nota').textContent=T('nota_hum',{t:fmt(ta,1)+' '+un(UT),r:fmt(ro,1)+' '+un(UT)});
      $('r-etq2').textContent=T('res_rocio');$('r-v2').textContent=fmt(ro,1)+' '+un(UT);
    }
    $('r-aire').textContent=fmt(ta,1)+' '+un(UT);
    $('r-dep').textContent=fmt(d.depresion,1)+' '+un(UT);
    $('r-ps').textContent=fmt(d.presion_saturacion,2)+' hPa';
    $('r-pv').textContent=fmt(d.presion_vapor,2)+' hPa';
    var pts=[],x;for(x=10;x<=100;x+=2.5){var q=detalle((function(){var o={};o[UT==='f'?'temperatura_f':'temperatura']=t;o.humedad=x;return o;})());if(!q.error)pts.push({x:x,y:q.rocio});}
    trazar($('g-curva'),pts,ta,{x:d.humedad,y:ro},[10,25,50,75,100],T('eje_x'),un(UT),T('aria_graf'),
      function(p){return T('leer',{h:fmt(p.x,1),s:fmt(p.y,1)+' '+un(UT)});});
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=MODO==='rocio'?T('voz_rocio',{s:fmt(ro,1)+' '+un(UT)}):T('voz_hum',{h:fmt(d.humedad,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){MODO=r.value;pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="ut"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===UT)return;
    var conv=function(x){return UT==='c'?x*1.8+32:(x-32)/1.8;},vt=parseFloat($('c-temperatura').value),vr=parseFloat($('c-rocio').value);
    var wt=isFinite(vt)?conv(vt):NaN,wr=isFinite(vr)?conv(vr):NaN;
    UT=nueva;CFG.campos.temperatura=conf('temperatura_'+UT);CFG.campos.rocio=conf('rocio_'+UT);
    ['temperatura','rocio'].forEach(function(k){$('u-'+k).textContent=un(UT);rango(k);});
    if(isFinite(wt)){$('c-temperatura').value=Math.round(wt*10)/10;sincronizar('temperatura');}
    if(isFinite(wr)){$('c-rocio').value=Math.round(wr*10)/10;sincronizar('rocio');}
    pintar();});});
  iniciarCopiar(ids,['ut','modo']);pintar();
})();
