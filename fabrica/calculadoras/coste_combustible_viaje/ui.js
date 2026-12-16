(function(){
  var ids=['distancia_km','consumo_l100','precio_litro','personas'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(d){
    var W=640,fila=34,H=d.sensibilidad.length*fila+8,ml=96,mr=84,max=d.sensibilidad[d.sensibilidad.length-1].coste||1,
      h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.sensibilidad.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr)*r.coste/max);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+fmt(r.consumo,1)+' l/100</text>'
        +'<rect class="'+(r.factor===1?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+dinero(r.coste,2)+'</text>';
    });
    $('g-sens').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-coste').innerHTML=dinero(d.coste,2);
    $('r-nota').textContent=T('nota_cifra');
    $('r-litros').textContent=fmt(d.litros,2)+' l';
    $('r-persona').textContent=dinero(d.coste_persona,2);
    $('r-km').textContent=dinero(d.coste_km,3);
    barras(d);
    $('r-tabla').innerHTML=d.sensibilidad.map(function(r){return '<tr><td>'+fmt(r.consumo,1)+' l/100 km</td><td class="n">'+dinero(r.coste,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{l:fmt(d.litros,1),c:dinero(d.coste,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
