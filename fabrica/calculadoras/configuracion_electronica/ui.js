(function(){
  var voz=null;
  parametrosUrl(['z']);
  function sup(t){return escapar(t).replace(/([1-7][spdf])([0-9]+)/g,'$1<sup>$2</sup>');}
  function grafico(d){
    var W=320,fila=24,H=d.capas.length*fila+6,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo')+': '+d.capas.join(', '))+'">';
    d.capas.forEach(function(k,i){
      var y=i*fila+4,a=Math.max(2,230*k/32);
      h+='<text class="cx-txt-f" x="44" y="'+(y+13)+'" text-anchor="end">n = '+(i+1)+'</text>'
        +'<rect class="cx-a" x="52" y="'+y+'" width="'+a.toFixed(1)+'" height="16"/>'
        +'<text class="cx-txt" x="'+(58+a).toFixed(1)+'" y="'+(y+13)+'">'+fmt(k)+'</text>';
    });
    $('g-capas').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle({z:$('c-z').value});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=sup(d.abreviada);
    $('r-nota').textContent=T('nota_res',{simbolo:d.simbolo,z:fmt(d.z)});
    $('r-completa').innerHTML=sup(d.completa);
    $('r-externa').textContent=fmt(d.externa)+' (n = '+d.n_capas+')';
    $('r-regla').innerHTML='<p>'+(d.excepcion?escapar(T('excepcion'))+' <b>'+sup(d.regla)+'</b>':escapar(T('sigue')))+'</p>';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+d.abreviada+'.';},700);
  }
  iniciarCampo('z');ligarCampo('z',pintar);
  iniciarCopiar(['z']);pintar();
})();
