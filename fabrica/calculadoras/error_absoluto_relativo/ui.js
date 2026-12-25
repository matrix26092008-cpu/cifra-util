(function(){
  var ids=['real','aproximado','medida','incertidumbre'],voz=null,PCT=CFG.pct!==undefined?CFG.pct:' %';
  if(CFG.modo){var ini=document.querySelector('input[name="modo"][value="'+CFG.modo+'"]');if(ini)ini.checked=true;}
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'valor';}
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumSignificantDigits:8}).format(v);}
  function c(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:4}).format(v):_formato({maximumSignificantDigits:4}).format(v);}
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    Array.prototype.forEach.call(document.querySelectorAll('[data-modos]'),function(el){el.classList.toggle('cx-oculto',el.getAttribute('data-modos')!==m);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-pct').textContent=c(d.resultado)+PCT;
    $('r-abs').textContent=n(d.absoluto);$('r-rel').textContent=c(d.relativo);
    if(m==='valor'){
      $('e-extra').textContent=T('res_dif');$('r-extra').textContent=(d.diferencia>0?'+':'')+n(d.diferencia);
      $('r-nota').textContent=d.diferencia>0?T('nota_exceso'):(d.diferencia<0?T('nota_defecto'):T('nota_exacto'));
    }else{
      $('e-extra').textContent=T('res_intervalo');$('r-extra').textContent=T('intervalo',{a:n(d.minimo),b:n(d.maximo)});
      $('r-nota').textContent=T('nota_medida',{m:n(+e.medida),u:n(d.absoluto)});
    }
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{p:c(d.resultado)+PCT,a:n(d.absoluto)});},700);
  }
  escuchar('c-',ids,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
