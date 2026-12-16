(function(){
  var ids=['fecha_nacimiento','anios_cotizados','meses_cotizados'],voz=null;
  ['anios_cotizados','meses_cotizados'].forEach(iniciarCampo);
  parametrosUrl(ids,[]);ids.forEach(sincronizar);
  if($('c-fecha_nacimiento').value==='')$('c-fecha_nacimiento').value=conf('fecha_nacimiento').valor;
  function fecha(iso){var p=iso.split('-');return p[2]+'/'+p[1]+'/'+p[0];}
  function am(m){var a=Math.floor(m/12),r=m%12;return fmt(a,0)+' '+T('u_anios')+(r?' '+T('y')+' '+fmt(r,0)+' '+T(r===1?'u_mes':'u_meses'):'');}
  /* Cuadro de la DT 7.ª (filas 2024 en adelante) con la fila que te aplica resaltada */
  function tabla(d){
    var h='',fila=d.fila_cuadro==='a partir de 2027'?2027:+d.fila_cuadro;
    for(var a=Math.min(2024,fila);a<=2027;a++){
      var c=CUADRO_DT7[a],sel=a===fila?' style="font-weight:700;color:var(--cx-acento)"':'';
      h+='<tr'+sel+'><td>'+(a===2027?T('desde_2027'):a)+'</td><td>'+escapar(T('o_mas',{c:am(c[0])}))+'</td><td>'+escapar(am(c[1]))+'</td></tr>';
    }
    $('r-tabla').innerHTML=h;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=am(d.edad_meses_total);
    $('r-nota').textContent=d.jubila_a_los_65?T('nota_65'):T('nota_general');
    $('r-fecha').textContent=fecha(d.fecha_jubilacion);
    $('r-fila').textContent=d.fila_cuadro==='a partir de 2027'?T('desde_2027'):d.fila_cuadro;
    $('r-umbral').textContent=am(d.cotizacion_para_65_meses);
    $('r-avisos').innerHTML=d.llega_al_minimo_15_anios?'':'<div class="cx-indicador fuera"><p>'+T('ind_15')+'</p><small>'+T('fuente_205')+'</small></div>';
    tabla(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{e:am(d.edad_meses_total),f:fecha(d.fecha_jubilacion)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
