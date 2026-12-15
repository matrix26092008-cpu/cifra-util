(function(){
  var ids=['precio','sueldo','pct_ingresos','entrada','anios','tin','seguro','combustible','mantenimiento'];
  function modo(){return $('c-modo-inverso').checked?'inverso':'directo';}
  function leer(){var e=leerCampos('c-',ids);e.modo=modo();return e;}
  function pintar(){
    var m=modo();
    $('f-precio').className='calc-campo'+(m==='directo'?'':' oculto');
    $('f-sueldo').className='calc-campo'+(m==='inverso'?'':' oculto');
    var d=detalle(leer());
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    if(m==='directo'){
      $('r-etq').textContent='Sueldo neto mensual necesario';$('r-principal').textContent=eur(d.sueldo_necesario,2);
      $('r-etq1').textContent='Importe del préstamo';$('r-1').textContent=eur(d.prestamo,2);
      $('r-etq2').textContent='Cuota mensual';$('r-2').textContent=eur(d.cuota,2);
      $('r-3').textContent=eur(d.gastos,2);
      $('r-etq4').textContent='Coste mensual total';$('r-4').textContent=eur(d.coste_mensual,2);
    }else{
      $('r-etq').textContent='Precio máximo del coche';$('r-principal').textContent=eur(d.precio_maximo,2);
      $('r-etq1').textContent='Presupuesto mensual (sueldo × porcentaje)';$('r-1').textContent=eur(d.presupuesto_mensual,2);
      $('r-etq2').textContent='Cuota máxima del préstamo';$('r-2').textContent=eur(d.cuota_maxima,2);
      $('r-3').textContent=eur(d.gastos,2);
      $('r-etq4').textContent='Préstamo máximo';$('r-4').textContent=eur(d.prestamo_maximo,2);
    }
  }
  escuchar('c-',ids,pintar);
  ['c-modo-directo','c-modo-inverso'].forEach(function(i){$(i).addEventListener('change',pintar);});
  pintar();
})();
