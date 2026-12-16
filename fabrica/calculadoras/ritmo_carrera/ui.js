(function(){
  var ids=['distancia_km','horas','minutos','segundos','distancia_objetivo_km'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function hms(s){s=Math.round(s);var h=Math.floor(s/3600),m=Math.floor((s%3600)/60),x=s%60;
    return (h>0?h+':'+(m<10?'0':'')+m:m)+':'+(x<10?'0':'')+x;}
  function ritmo(s){var t=Math.round(s),m=Math.floor(t/60),x=t%60;return m+':'+(x<10?'0':'')+x;}
  function marcarPreset(){
    var v=parseFloat($('c-distancia_objetivo_km').value);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="preset"]'),function(r){r.checked=(Math.abs(parseFloat(r.value)-v)<1e-9);});
  }
  function barras(d){
    var W=640,fila=34,H=d.tabla.length*fila+8,ml=78,mr=88,max=Math.max.apply(null,d.tabla.map(function(r){return r.tiempo_s;})),
      h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.tabla.forEach(function(r,k){
      var y=k*fila+4,w=(W-ml-mr)*r.tiempo_s/max;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(r.nombre==='media'?T('media'):r.nombre==='maratón'?T('maraton'):r.nombre)+'</text>'
        +'<rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+hms(r.tiempo_s)+'</text>';
    });
    $('g-dist').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-ritmo').innerHTML=ritmo(d.ritmo_s_km)+'<small>min/km</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-vel').textContent=fmt(d.velocidad_kmh,2)+' km/h';
    $('r-tiempo').textContent=hms(d.tiempo_s);
    $('r-etq-pred').textContent=T('res_pred_en',{d:fmt(+e.distancia_objetivo_km,Math.min(4,(String(+e.distancia_objetivo_km).split('.')[1]||'').length))});
    $('r-pred').textContent=hms(d.pred_tiempo_s);
    $('r-pred-ritmo').textContent=ritmo(d.pred_ritmo_s_km)+' min/km · '+fmt(d.pred_velocidad_kmh,2)+' km/h';
    barras(d);
    $('r-tabla').innerHTML=d.tabla.map(function(r){var n=r.nombre==='media'?T('media'):r.nombre==='maratón'?T('maraton'):r.nombre;
      return '<tr><td>'+escapar(n)+' ('+fmt(r.km,r.km%1?4:0)+' km)</td><td class="n">'+hms(r.tiempo_s)+'</td><td class="n">'+ritmo(r.ritmo_s_km)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:ritmo(d.ritmo_s_km),p:hms(d.pred_tiempo_s)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,function(){if(k==='distancia_objetivo_km')marcarPreset();pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="preset"]'),function(r){r.addEventListener('change',function(){
    $('c-distancia_objetivo_km').value=r.value;sincronizar('distancia_objetivo_km');pintar();});});
  marcarPreset();iniciarCopiar(ids);pintar();
})();
