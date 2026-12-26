(function(){
  var ids=['q1','w','t1','t2'],VE={calor:['q1','w'],carnot:['t1','t2']},voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'calor';}
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(r){
    var a=280*r/100;
    $('g-x').innerHTML='<svg viewBox="0 0 320 100" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<rect class="cx-a" x="20" y="34" width="'+a.toFixed(1)+'" height="30"/>'
      +'<rect x="20" y="34" width="280" height="30" fill="none" stroke="var(--cx-suave)"/>'
      +'<text class="cx-txt-f" x="20" y="24">'+escapar(T('util')+': '+num(r)+' %')+'</text>'
      +'<text class="cx-txt-f" x="300" y="84" text-anchor="end">'+escapar(T('resto')+': '+num(100-r)+' %')+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',VE[m].indexOf(k)<0);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal=num(d.resultado)+' %';
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=principal;
    $('l-cedido').classList.toggle('cx-oculto',d.cedido===null);
    $('r-cedido').textContent=d.cedido===null?'':num(d.cedido)+' J';
    $('r-resto').textContent=num(d.perdido_pct)+' %';
    grafico(d.resultado);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+m)+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
