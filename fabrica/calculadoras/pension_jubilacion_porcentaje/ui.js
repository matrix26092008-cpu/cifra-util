(function(){
  var ids=['fecha_nacimiento','anios_cotizados','meses_cotizados','base_reguladora'],voz=null;
  ['anios_cotizados','meses_cotizados','base_reguladora'].forEach(iniciarCampo);
  parametrosUrl(ids,[]);ids.forEach(sincronizar);
  if($('c-fecha_nacimiento').value==='')$('c-fecha_nacimiento').value=conf('fecha_nacimiento').valor;
  function fecha(iso){var p=iso.split('-');return p[2]+'/'+p[1]+'/'+p[0];}
  function edad(d){return fmt(d.edad_anios,0)+' '+T('u_anios')+(d.edad_meses?' '+T('y')+' '+fmt(d.edad_meses,0)+' '+T(d.edad_meses===1?'u_mes':'u_meses'):'');}
  /* Curva del porcentaje según los años cotizados (mismo año de jubilación) y punto del usuario */
  function grafico(d){
    var W=640,H=230,ml=44,mr=14,mt=12,mb=30,amin=10,amax=40;
    var X=function(m){return ml+(m/12-amin)/(amax-amin)*(W-ml-mr);},Y=function(p){return mt+(1-p/100)*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var p=0;p<=100;p+=25)h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(p).toFixed(1)+'" y2="'+Y(p).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-8)+'" y="'+(Y(p)+4).toFixed(1)+'" text-anchor="end">'+p+' %</text>';
    for(var a=amin;a<=amax;a+=5)h+='<text class="cx-txt" x="'+X(a*12).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+a+'</text>';
    var l='';for(var m=amin*12;m<=amax*12;m+=3)l+=(m===amin*12?'M':'L')+X(m).toFixed(1)+' '+Y(porcentajePension(m,d.anio_jubilacion)).toFixed(1);
    h+='<path class="cx-la" d="'+l+'"/>';
    var mu=Math.max(amin*12,Math.min(amax*12,d.meses_cotizados_total));
    h+='<circle cx="'+X(mu).toFixed(1)+'" cy="'+Y(d.porcentaje).toFixed(1)+'" r="6" style="fill:var(--cx-acento)"/>';
    h+='<text class="cx-txt-f" x="'+X(mu).toFixed(1)+'" y="'+(Y(d.porcentaje)-12).toFixed(1)+'" text-anchor="middle">'+escapar(pct(d.porcentaje,2))+'</text></svg>';
    $('g-pct').innerHTML=h;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=dinero(d.pension_mensual,2)+'<small>'+escapar(T('por_mes'))+'</small>';
    $('r-nota').textContent=d.sin_derecho?T('nota_sin_derecho'):T('nota',{p:pct(d.porcentaje,2),t:d.tramo_porcentajes});
    $('r-pct').textContent=pct(d.porcentaje,2);
    $('r-edad').textContent=edad(d);
    $('r-fecha').textContent=fecha(d.fecha_jubilacion);
    $('r-anual').textContent=dinero(d.pension_anual,2);
    var h='';
    if(d.sin_derecho)h+='<div class="cx-indicador fuera"><p>'+T('ind_sin_derecho')+'</p><small>'+T('fuente_205')+'</small></div>';
    if(d.tope_aplicado)h+='<div class="cx-indicador fuera"><p>'+T('ind_tope',{s:dinero(d.pension_sin_tope,2),m:dinero(d.pension_maxima,2)})+'</p><small>'+T('fuente_tope')+'</small></div>';
    if(d.anio_jubilacion>2026&&!d.sin_derecho)h+='<div class="cx-indicador"><p>'+T('ind_futuro',{a:d.anio_jubilacion})+'</p></div>';
    $('r-avisos').innerHTML=h;
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.pension_mensual,2),p:pct(d.porcentaje,2),e:edad(d)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
