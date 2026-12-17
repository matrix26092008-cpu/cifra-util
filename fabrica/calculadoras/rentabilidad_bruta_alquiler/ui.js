(function(){
  var ids=['alquiler_mensual','precio'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-rent').innerHTML=fmt(d.rentabilidad_bruta,2)+'<small> % '+escapar(T('al_anio'))+'</small>';
    $('r-nota').textContent=T('nota_cifra',{a:dinero(d.alquiler_anual,0),p:dinero(+e.precio,0)});
    $('r-anual').textContent=dinero(d.alquiler_anual,0);
    $('r-anios').textContent=fmt(d.anios_igualar_precio,1)+' '+T('uni_anios');
    var W=640,ml=118,mr=84,fila=40,H=16+d.escenarios.length*fila,mx=0,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.escenarios.forEach(function(q){mx=Math.max(mx,q.rentabilidad);});
    d.escenarios.forEach(function(q,i){
      var y=8+i*fila,w=Math.max(2,(W-ml-mr)*q.rentabilidad/(mx*1.05)),etq=q.variacion===0?T('precio_indicado'):(q.variacion>0?'+':'−')+Math.abs(q.variacion)+' %';
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(etq)+'</text><rect class="'+(q.variacion===0?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+fmt(q.rentabilidad,2)+' %</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:fmt(d.rentabilidad_bruta,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
