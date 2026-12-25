(function(){
  var ids=['ca','ga','Ma','cb','gb','Mb','cp','Mp'],voz=null;
  parametrosUrl(ids);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function g(x){return num(x)+' g';}
  function grafico(d){
    var W=320,L=300,tope=Math.max(d.usa_a+d.sobra_a,d.usa_b+d.sobra_b)||1;
    function barra(y,usa,sobra,txt){var a=usa/tope*L,b=sobra/tope*L;
      return '<text class="cx-txt" x="8" y="'+(y-6)+'">'+escapar(txt)+'</text><rect class="cx-a" x="8" y="'+y+'" width="'+a.toFixed(1)+'" height="20"/><rect class="cx-b" x="'+(8+a).toFixed(1)+'" y="'+y+'" width="'+b.toFixed(1)+'" height="20"/>';}
    $('g-lim').innerHTML='<svg viewBox="0 0 '+W+' 112" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +barra(22,d.usa_a,d.sobra_a,T('reac_a')+': '+g(d.usa_a)+' + '+g(d.sobra_a))
      +barra(76,d.usa_b,d.sobra_b,T('reac_b')+': '+g(d.usa_b)+' + '+g(d.sobra_b))+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var lim=T(['lim_0','reac_a','reac_b'][d.limitante]);
    var nota=d.limitante===0?T('nota_0'):T('nota',{r:lim,s:g(d.sobra),o:T(d.limitante===1?'reac_b':'reac_a')});
    $('r-principal').textContent=g(d.producto);
    $('r-nota').textContent=nota;
    $('r-lim').textContent=lim;
    $('r-producto').textContent=g(d.producto);
    $('r-moles').textContent=num(d.moles_producto)+' mol';
    ['usa_a','usa_b','sobra_a','sobra_b'].forEach(function(k){$('r-'+k).textContent=g(d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+g(d.producto)+'. '+nota;},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
