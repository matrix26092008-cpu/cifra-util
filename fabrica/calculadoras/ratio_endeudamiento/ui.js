(function(){
  var ids=['ingresos','hipoteca','prestamos','tarjetas'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barra(e,d){
    var W=640,H=70,ml=6,mr=6,w=W-ml-mr,ing=+e.ingresos,x=ml,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<rect x="'+ml+'" y="22" width="'+w+'" height="26" rx="4" style="fill:var(--cx-linea)"/>';
    [[+e.hipoteca||0,'cx-a'],[+e.prestamos||0,'cx-b'],[+e.tarjetas||0,'cx-c']].forEach(function(s){
      var a=Math.min(s[0]/ing,1)*w;if(x+a>ml+w)a=ml+w-x;if(a>0)h+='<rect class="'+s[1]+'" x="'+x.toFixed(1)+'" y="22" width="'+a.toFixed(1)+'" height="26"/>';x+=a;});
    var m=ml+0.4*w;
    h+='<line x1="'+m+'" x2="'+m+'" y1="14" y2="56" style="stroke:var(--cx-alerta);stroke-width:2"/><text class="cx-txt-f" x="'+m+'" y="10" text-anchor="middle">'+escapar(T('marca_limite',{l:d.limite_bde}))+'</text>'
      +'<text class="cx-txt" x="'+ml+'" y="66">0 %</text><text class="cx-txt" x="'+(ml+w)+'" y="66" text-anchor="end">100 %</text></svg>';
    $('g-ratio').innerHTML=h;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-ratio').innerHTML=fmt(d.ratio,1)+'<small>% '+escapar(T('de_ingresos'))+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-cuotas').textContent=dinero(d.cuotas_totales,2);
    $('r-libre').textContent=dinero(d.libre,2)+' ('+pct(d.libre_pct,1)+')';
    $('e-margen').textContent=T(d.supera_limite?'res_exceso':'res_margen');
    $('r-margen').textContent=dinero(Math.abs(d.margen_hasta_limite),2);
    var ind=$('r-ind');ind.className='cx-indicador'+(d.supera_limite?' fuera':'');
    ind.innerHTML='<p>'+escapar(T(d.supera_limite?'ind_supera':'ind_dentro',{l:d.limite_bde}))+'</p><small>'+escapar(T('ind_fuente'))+'</small>';
    barra(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:fmt(d.ratio,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
