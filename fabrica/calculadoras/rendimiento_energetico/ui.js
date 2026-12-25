(function(){
  var ids=['total','util','r'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function porc(x){return _formato({style:'percent',maximumFractionDigits:2}).format(x/100);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'rendimiento';}
  function grafico(d){
    var W=320,H=110,a=W*d.r/100;
    $('g-re').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo')+': '+porc(d.r))+'">'
      +'<rect class="cx-b" x="0" y="24" width="'+W+'" height="44" rx="6"/>'
      +'<rect class="cx-a" x="0" y="24" width="'+a.toFixed(1)+'" height="44" rx="6"/>'
      +'<text class="cx-txt-f" x="0" y="16">'+escapar(T('r_util')+': '+porc(d.r))+'</text>'
      +'<text class="cx-txt-f" x="'+W+'" y="90" text-anchor="end">'+escapar(T('r_perdida')+': '+porc(100-d.r))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    $('f-total').classList.toggle('cx-oculto',m==='total');
    $('f-util').classList.toggle('cx-oculto',m==='util');
    $('f-r').classList.toggle('cx-oculto',m==='rendimiento');
    $('r-etq').textContent=T('res_'+m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=m==='rendimiento'?porc(d.r):num(m==='util'?d.util:d.total);
    $('r-nota').textContent=T('nota_perdida',{p:num(d.perdida)});
    $('r-r').textContent=porc(d.r);$('r-util').textContent=num(d.util);$('r-perdida').textContent=num(d.perdida);$('r-total').textContent=num(d.total);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+m)+': '+$('r-principal').textContent+'. '+$('r-nota').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
