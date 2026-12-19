(function(){
  var ids=['base_reguladora_diaria','jornada_pct'],rad=['hijos'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,rad);ids.forEach(sincronizar);
  function radio(n){var el=document.querySelector('input[name="'+n+'"]:checked');return el?el.value:'';}
  /* Barras horizontales sencillas: [[etiqueta, valor, clase]] */
  function barras(l){
    var W=640,fh=34,ml=180,mr=110,H=l.length*fh+10,max=0;l.forEach(function(x){max=Math.max(max,x[1]);});if(!(max>0))max=1;
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    l.forEach(function(x,i){var y=6+i*fh,w=Math.max(0,x[1]/max*(W-ml-mr));
      h+='<text class="cx-txt" x="'+(ml-8)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(x[0])+'</text><rect class="'+x[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="4"/><text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+18)+'">'+escapar(dinero(x[1],2))+'</text>';});
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.hijos=radio('hijos');
    var d=detalle(e);if(d.error){mostrarError(d.error);return;}mostrarError('');
    $('r-principal').innerHTML=dinero(d.primeros_180,2)+'<small>'+escapar(T('por_mes'))+'</small>';
    $('r-nota').textContent=d.primeros_180_tope?T('nota_'+d.primeros_180_tope):T('nota');
    $('r-desde_181').textContent=dinero(d.desde_181,2);$('r-br_mensual').textContent=dinero(d.base_reguladora_mensual,2);
    $('r-minimo').textContent=dinero(d.tope_minimo,2);$('r-maximo').textContent=dinero(d.tope_maximo,2);
    $('r-avisos').innerHTML=Number(e.jornada_pct)<100?'<div class="cx-indicador"><p>'+T('ind_parcial')+'</p></div>':'';
    barras([[T('g_180'),d.primeros_180,'cx-a'],[T('g_181'),d.desde_181,'cx-b'],[T('g_max'),d.tope_maximo,'cx-c']]);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:dinero(d.primeros_180,2),b:dinero(d.desde_181,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  document.querySelectorAll('input[name="hijos"]').forEach(function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,rad);pintar();
})();
