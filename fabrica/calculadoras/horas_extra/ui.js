(function(){
  var ids=['jornada_semanal','jornada_completa','semanas','horas_trabajadas','horas_extra_previas'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function h(x){return fmt(x,Math.abs(x-Math.round(x))<0.005?0:2)+' h';}
  function barras(d){
    var W=640,fila=40,ml=10,mr=80,filas=[{g:d.acumuladas,c:d.supera_limite?'cx-c':'cx-a',t:T('b_acum')},{g:d.limite_anual,c:'cx-b',t:T('b_limite')}],
      max=Math.max(d.acumuladas,d.limite_anual,1),H=filas.length*fila+6,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr)*r.g/max);
      s+='<text class="cx-txt" x="'+ml+'" y="'+(y+11)+'">'+escapar(r.t)+'</text><rect class="'+r.c+'" x="'+ml+'" y="'+(y+16)+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+30)+'">'+h(r.g)+'</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-extras').innerHTML=fmt(d.extras,2)+'<small>h</small>';
    $('r-nota').textContent=d.faltan>0?T('nota_faltan',{f:h(d.faltan)}):T('nota_extras');
    $('r-ordinarias').textContent=h(d.ordinarias);
    $('r-limite').textContent=h(d.limite_anual);
    $('r-acumuladas').textContent=h(d.acumuladas);
    $('r-restantes').textContent=d.restantes>=0?h(d.restantes):'−'+h(-d.restantes);
    var ind=$('r-indicador');ind.classList.toggle('fuera',d.supera_limite);
    $('r-ind-txt').textContent=d.supera_limite?T('ind_supera',{x:h(-d.restantes)}):T('ind_ok',{r:h(d.restantes)});
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{e:fmt(d.extras,2),r:h(d.restantes)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
