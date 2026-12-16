(function(){
  var ids=['potencia_w','horas_dia','dias','precio_kwh'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(d){
    var W=640,fila=34,H=d.periodos.length*fila+8,ml=84,mr=150,max=d.periodos[d.periodos.length-1].kwh||1,
      h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.periodos.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr)*r.kwh/max);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(T('per_'+r.id))+'</text>'
        +'<rect class="'+(k===3?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+fmt(r.kwh,r.kwh<10?2:1)+' kWh · '+dinero(r.coste,2)+'</text>';
    });
    $('g-per').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-coste').innerHTML=dinero(d.coste,2);
    $('r-nota').textContent=T('nota_cifra',{d:fmt(+$('c-dias').value,0)});
    $('r-kwh').textContent=fmt(d.kwh,2)+' kWh';
    $('r-kwh-dia').textContent=fmt(d.kwh_dia,2)+' kWh · '+dinero(d.coste_dia,2);
    $('r-coste-hora').textContent=dinero(d.coste_hora,3);
    barras(d);
    $('r-tabla').innerHTML=d.periodos.map(function(r){return '<tr><td>'+escapar(T('per_'+r.id))+'</td><td class="n">'+fmt(r.kwh,2)+'</td><td class="n">'+dinero(r.coste,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{k:fmt(d.kwh,2),c:dinero(d.coste,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
