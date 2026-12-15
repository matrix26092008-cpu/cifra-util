(function(){
  var ids=['precio','sueldo','pct_ingresos','entrada','anios','tin','seguro','combustible','mantenimiento'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function modo(){return $('c-modo-inverso').checked?'inverso':'directo';}
  function leer(){var e=leerCampos('c-',ids);e.modo=modo();return e;}
  function trozos(partes){
    var tot=0;partes.forEach(function(p){tot+=p.v;});
    $('g-leyenda').innerHTML=partes.map(function(p){return '<span><i style="background:'+p.c+';opacity:'+p.o+'"></i>'+escapar(p.n)+' <b>'+dinero(p.v,0)+'</b></span>';}).join('');
    $('g-barra').innerHTML=partes.map(function(p){return '<i style="width:'+(tot>0?p.v/tot*100:0).toFixed(2)+'%;background:'+p.c+';opacity:'+p.o+'"></i>';}).join('');
  }
  function pintar(){
    var m=modo();
    $('f-precio').classList.toggle('cx-oculto',m!=='directo');$('f-sueldo').classList.toggle('cx-oculto',m!=='inverso');
    var e=leer(),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var ac='var(--cx-acento)',gr='var(--cx-suave)',seg=+e.seguro||0,com=+e.combustible||0,man=+e.mantenimiento||0;
    if(m==='directo'){
      $('r-etq').textContent=T('res_sueldo');$('r-principal').innerHTML=dinero(d.sueldo_necesario,0)+'<small>'+escapar(T('por_mes'))+'</small>';
      $('r-nota').textContent=T('nota_directo',{p:fmt(+e.pct_ingresos,+e.pct_ingresos%1?1:0)});
      $('r-etq1').textContent=T('res_prestamo');$('r-1').textContent=dinero(d.prestamo,2);
      $('r-etq2').textContent=T('res_cuota');$('r-2').textContent=dinero(d.cuota,2);
      $('r-3').textContent=dinero(d.gastos,2);
      $('r-etq4').textContent=T('res_coste');$('r-4').textContent=dinero(d.coste_mensual,2);
      $('g-titulo').textContent=T('graf_coste');
      trozos([{n:T('res_cuota'),v:d.cuota,c:ac,o:1},{n:T('seguro_c'),v:seg,c:gr,o:.85},{n:T('combustible_c'),v:com,c:gr,o:.55},{n:T('mantenimiento_c'),v:man,c:gr,o:.3}].filter(function(p){return p.v>0;}));
      clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_directo',{s:dinero(d.sueldo_necesario,0)});},700);
    }else{
      $('r-etq').textContent=T('res_precio_max');$('r-principal').textContent=dinero(d.precio_maximo,0);
      $('r-nota').textContent=T('nota_inverso',{p:fmt(+e.pct_ingresos,+e.pct_ingresos%1?1:0)});
      $('r-etq1').textContent=T('res_presupuesto');$('r-1').textContent=dinero(d.presupuesto_mensual,2);
      $('r-etq2').textContent=T('res_cuota_max');$('r-2').textContent=dinero(d.cuota_maxima,2);
      $('r-3').textContent=dinero(d.gastos,2);
      $('r-etq4').textContent=T('res_prestamo_max');$('r-4').textContent=dinero(d.prestamo_maximo,2);
      $('g-titulo').textContent=T('graf_presupuesto');
      trozos([{n:T('res_cuota'),v:d.cuota_maxima,c:ac,o:1},{n:T('seguro_c'),v:seg,c:gr,o:.85},{n:T('combustible_c'),v:com,c:gr,o:.55},{n:T('mantenimiento_c'),v:man,c:gr,o:.3}].filter(function(p){return p.v>0;}));
      clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_inverso',{p:dinero(d.precio_maximo,0)});},700);
    }
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  ['c-modo-directo','c-modo-inverso'].forEach(function(i){$(i).addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
