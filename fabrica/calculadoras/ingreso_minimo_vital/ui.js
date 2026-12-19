(function(){
  var ids=['adultos','menores','ingresos_anuales'],rad=['monoparental','discapacidad65'],voz=null;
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
    var e=leerCampos('c-',ids);e.monoparental=radio('monoparental');e.discapacidad65=radio('discapacidad65');
    var d=detalle(e);if(d.error){mostrarError(d.error);return;}mostrarError('');
    $('r-principal').innerHTML=dinero(d.cuantia_mensual,2)+'<small>'+escapar(T('por_mes'))+'</small>';
    $('r-nota').textContent=d.sin_derecho_por_ingresos?T('nota_sin'):T('nota',{r:dinero(d.renta_garantizada,2)});
    $('r-rg').textContent=dinero(d.renta_garantizada,2);$('r-factor').textContent=d.factor_pct+' %';
    $('r-ingresos_m').textContent=dinero(d.ingresos_mensuales,2);$('r-anual').textContent=dinero(d.cuantia_anual,2);
    var h='';if(d.sin_derecho_por_ingresos)h+='<div class="cx-indicador fuera"><p>'+T('ind_sin')+'</p></div>';
    if(Number(e.menores)>0)h+='<div class="cx-indicador"><p>'+T('ind_infancia')+'</p></div>';
    $('r-avisos').innerHTML=h;
    barras([[T('g_rg'),d.renta_garantizada,'cx-b'],[T('g_ing'),d.ingresos_mensuales,'cx-c'],[T('g_imv'),d.cuantia_mensual,'cx-a']]);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.cuantia_mensual,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  document.querySelectorAll('input[type="radio"]').forEach(function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,rad);pintar();
})();
