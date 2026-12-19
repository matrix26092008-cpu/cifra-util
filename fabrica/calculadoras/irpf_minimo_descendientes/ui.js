(function(){
  var ids=['ccaa','hijos','menores3'],rad=['hijos_compartidos'],voz=null;
  ['hijos','menores3'].forEach(iniciarCampo);$('c-ccaa').value=conf('ccaa').valor;
  parametrosUrl(ids,rad);ids.forEach(sincronizar);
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
    var e=leerCampos('c-',ids);e.hijos_compartidos=radio('hijos_compartidos');
    var d=detalle(e);if(d.error){mostrarError(d.error);return;}mostrarError('');
    $('r-principal').innerHTML=dinero(d.minimo_desc_estatal,2)+'<small>'+escapar(T('al_anio'))+'</small>';
    $('r-nota').textContent=T('nota',{a:dinero(d.ahorro_total,2)});
    $('r-estatal').textContent=dinero(d.minimo_desc_estatal,2);$('r-autonomico').textContent=dinero(d.minimo_desc_autonomico,2);
    $('r-ahorro_e').textContent=dinero(d.ahorro_estatal,2);$('r-ahorro_a').textContent=dinero(d.ahorro_autonomico,2);
    $('r-base_min').textContent=dinero(d.base_minima_necesaria,2);
    $('r-avisos').innerHTML=e.hijos_compartidos==='true'?'<div class="cx-indicador"><p>'+T('ind_comp')+'</p></div>':'';
    barras([[T('g_min_e'),d.minimo_desc_estatal,'cx-b'],[T('g_min_a'),d.minimo_desc_autonomico,'cx-b'],[T('g_ahorro'),d.ahorro_total,'cx-a']]);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:dinero(d.minimo_desc_estatal,2),a:dinero(d.ahorro_total,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  document.querySelectorAll('input[name="hijos_compartidos"]').forEach(function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,rad);pintar();
})();
