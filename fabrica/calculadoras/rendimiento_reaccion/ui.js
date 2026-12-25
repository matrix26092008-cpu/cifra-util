(function(){
  var ids=['real','teorico','rend'],MODOS=['rend','real','teorico'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:MODOS[0];}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(['um']),['modo']);
  function ajustar(){var m=modo();ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);sincronizar(k);});}
  ajustar();
  function con(k,x){return k==='rend'?T('pct',{x:num(x)}):num(x)+' '+$('c-um').value;}
  function grafico(d){
    var W=640,H=124,x0=8,L=W-16,tope=Math.max(d.teorico,d.real)||1;
    function barra(y,v,cl,txt){return '<text class="cx-txt" x="'+x0+'" y="'+(y-6)+'">'+escapar(txt)+'</text><rect class="'+cl+'" x="'+x0+'" y="'+y+'" width="'+(v/tope*L).toFixed(1)+'" height="22" rx="3"/>';}
    $('g-rend').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +barra(24,d.teorico,'cx-b',T('r_teorico')+': '+con('teorico',d.teorico))
      +barra(84,d.real,'cx-a',T('r_real')+': '+con('real',d.real)+' ('+con('rend',d.rend)+')')+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids.concat(['um']));e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T('m_'+m);
    $('r-principal').textContent=con(m,d[m]);
    var nota=d.real>d.teorico?T('nota_exceso'):T('nota',{r:num(d.rend)});
    $('r-nota').textContent=nota;
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    $('r-diferencia').textContent=con('real',d.diferencia);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('m_'+m)+': '+con(m,d[m])+'. '+nota;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',['um'],pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(['um']),['modo']);pintar();
})();
