(function(){
  var campos=['precio_a','cantidad_a','precio_b','cantidad_b','precio_c','cantidad_c'],sels=['unidad_a','unidad_b','unidad_c'],ids=campos.concat(sels),voz=null;
  campos.forEach(iniciarCampo);parametrosUrl(ids);
  if(!new URLSearchParams(location.search).has('unidad_a')){$('c-unidad_a').value='g';$('c-unidad_b').value='kg';$('c-unidad_c').value='g';}
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var u=d.unidad_base,suf=u==='kg'?T('por_kg'):(u==='l'?T('por_l'):T('por_ud')),O=['a','b','c'],nombre={a:'A',b:'B',c:'C'};
    $('r-mejor').innerHTML=dinero(d.mejor_ppu,2)+'<small>'+escapar(suf.replace('€',''))+'</small>';
    $('r-nota').textContent=(d.empate?T('nota_empate'):T('nota_mejor',{o:nombre[d.mejor]}))+(d.ahorro_pct>0?'. '+T('nota_ahorro',{a:fmt(d.ahorro_pct,1)}):'');
    var filas=[];
    O.forEach(function(k){
      var v=d['ppu_'+k],fila=$('r-'+k);
      if(k==='c')$('f-c').classList.toggle('cx-oculto',v===null);
      if(v===null)return;
      fila.textContent=fmt(v,2)+' '+suf;
      filas.push({etq:T('res_'+k),v:v,clase:(k===d.mejor?'cx-a':'cx-b'),txt:dinero(v,2)});
    });
    var max=Math.max.apply(null,filas.map(function(f){return f.v;}))*1.25,W=640,H=20+filas.length*44,ml=90,mr=80,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){var y=10+i*44,w=Math.max(2,(W-ml-mr)*f.v/max);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text><rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+escapar(f.txt)+'</text>';});
    $('g-barras').innerHTML=s+'</svg>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{o:nombre[d.mejor],p:dinero(d.mejor_ppu,2),u:T('unid_'+u)});},700);
  }
  campos.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',sels,pintar);
  iniciarCopiar(ids);pintar();
})();
