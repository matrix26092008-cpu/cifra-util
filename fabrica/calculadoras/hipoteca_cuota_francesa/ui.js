(function(){
  var ids=['precio','ahorro','anios','tin'];
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-cuota').textContent=eur(d.cuota,2);
    $('r-prestamo').textContent=eur(d.prestamo,2);
    $('r-intereses').textContent=eur(d.intereses_totales,2);
    $('r-total').textContent=eur(d.total_pagado,2);
    $('r-pct').textContent=fmt(d.pct_financiado,1)+' %';
  }
  escuchar('c-',ids,pintar);pintar();
})();
