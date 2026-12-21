(function(){
  var ids=['km','consumo_kwh_100km','precio_kwh','perdidas_pct'],voz=null,DIST=[100,500,1000,10000];
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function filas(e){return DIST.map(function(k){var d=detalle({km:k,consumo_kwh_100km:e.consumo_kwh_100km,precio_kwh:e.precio_kwh,perdidas_pct:e.perdidas_pct});return {km:k,kwh:d.kwh,coste:d.coste};});}
  function barras(f){
    var W=640,fila=34,H=f.length*fila+8,ml=84,mr=170,max=f[f.length-1].coste||1,
      h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    f.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr)*r.coste/max);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+fmt(r.km,0)+' '+T('u_dist')+'</text>'
        +'<rect class="'+(k===3?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+dinero(r.coste,2)+' · '+fmt(r.kwh,r.kwh<10?2:0)+' kWh</text>';
    });
    $('g-dist').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-coste').innerHTML=dinero(d.coste,2);
    $('r-nota').textContent=T('nota_cifra',{k:fmt(+e.km,0)});
    $('r-kwh').textContent=fmt(d.kwh,2)+' kWh';
    $('r-100').textContent=dinero(d.coste_100km,2);
    $('r-km').textContent=dinero(d.coste_km,3);
    var f=filas(e);barras(f);
    $('r-tabla').innerHTML=f.map(function(r){return '<tr><td>'+fmt(r.km,0)+' '+T('u_dist')+'</td><td class="n">'+fmt(r.kwh,2)+'</td><td class="n">'+dinero(r.coste,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{k:fmt(d.kwh,2),c:dinero(d.coste,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
