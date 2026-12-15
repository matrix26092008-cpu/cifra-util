(function(){
  var ids=['peso','repeticiones'];
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-media').textContent=fmt(d.media,1)+' kg';
    $('r-epley').textContent=fmt(d.epley,1)+' kg';
    $('r-brzycki').textContent=fmt(d.brzycki,1)+' kg';
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.pct+' %</td><td class="n">'+fmt(r.peso,1)+'</td></tr>';}).join('');
  }
  escuchar('c-',ids,pintar);pintar();
})();
