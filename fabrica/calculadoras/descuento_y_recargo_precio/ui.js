(function(){
  var campos=['precio_inicial','porcentaje_1','porcentaje_2','porcentaje_3','porcentaje_4'],sels=['tipo_1','tipo_2','tipo_3','tipo_4'],ids=campos.concat(sels),voz=null;
  campos.forEach(iniciarCampo);parametrosUrl(ids);campos.forEach(sincronizar);
  function sgn(x){return (x>0?'+':(x<0?'−':''))+dinero(Math.abs(x),2);}
  function barras(d,pi){
    var filas=[{etq:T('graf_inicial'),v:pi,clase:'cx-b'}].concat(d.pasos.map(function(p){return {etq:T('graf_paso',{n:p.paso}),v:p.precio,clase:(p.tipo==='descuento'?'cx-b':'cx-b')};}));
    filas[filas.length-1].clase='cx-a';
    var max=Math.max.apply(null,filas.map(function(f){return f.v;}))*1.3||1,W=640,fila=40,H=filas.length*fila+8,ml=90,mr=110,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){var y=4+i*fila,w=Math.max(2,(W-ml-mr)*f.v/max);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text><rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+17)+'">'+dinero(f.v,2)+'</text>';});
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var pi=+e.precio_inicial;
    $('r-final').innerHTML=dinero(d.precio_final,2);
    $('r-nota').textContent=d.variacion_pct<0?T('nota_baja',{p:fmt(-d.variacion_pct,2)}):(d.variacion_pct>0?T('nota_sube',{p:fmt(d.variacion_pct,2)}):T('nota_igual'));
    $('r-dif').textContent=sgn(d.diferencia);
    $('r-var').textContent=(d.variacion_pct>0?'+':(d.variacion_pct<0?'−':''))+fmt(Math.abs(d.variacion_pct),2)+' %';
    $('r-suma').textContent=(d.suma_porcentajes>0?'+':(d.suma_porcentajes<0?'−':''))+fmt(Math.abs(d.suma_porcentajes),2)+' % → '+dinero(d.precio_si_se_suman,2);
    barras(d,pi);
    $('r-tabla').innerHTML=d.pasos.map(function(p){return '<tr><td>'+escapar(T('graf_paso',{n:p.paso}))+': '+(p.tipo==='descuento'?'−':'+')+fmt(p.porcentaje,2)+' %</td><td class="n">'+dinero(p.base,2)+'</td><td class="n">'+sgn(p.importe)+'</td><td class="n">'+dinero(p.precio,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:dinero(pi,2),f:dinero(d.precio_final,2)});},700);
  }
  campos.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',sels,pintar);
  iniciarCopiar(ids);pintar();
})();
