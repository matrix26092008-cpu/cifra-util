(function(){
  var ids=['modo','sistema','plano','escala','real'],campos=['plano','escala','real'],voz=null;
  if(CFG.campos.sistema&&CFG.campos.sistema.valor)$('c-sistema').value=CFG.campos.sistema.valor;
  parametrosUrl(['modo','sistema'],[]);
  if(['real','plano','escala'].indexOf($('c-modo').value)<0)$('c-modo').value='real';
  if(['metrico','imperial'].indexOf($('c-sistema').value)<0)$('c-sistema').value='metrico';
  parametrosUrl(campos,[]);campos.forEach(iniciarCampo);campos.forEach(sincronizar);
  function n4(x){return _formato({maximumSignificantDigits:x>=10000?12:6}).format(x);}
  function pintar(){
    var e=leerCampos('c-',ids),m=e.modo,met=e.sistema==='metrico';
    var up=met?'cm':'in',ur=met?'m':'ft';
    $('u-plano').textContent=up;$('u-real').textContent=ur;
    campos.forEach(function(c){$('f-'+c).classList.toggle('cx-oculto',c===m);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var f=met?100:12;
    var princ=m==='escala'?'1 : '+n4(d.escala):n4(d.resultado)+' '+(m==='plano'?up:ur);
    $('r-etq').textContent=T('r_'+m);
    $('r-principal').textContent=princ;
    $('r-nota').textContent=m==='real'?n4(d.plano)+' '+up+' × '+n4(d.escala)+' ÷ '+f+' = '+princ
      :m==='plano'?n4(d.real)+' '+ur+' × '+f+' ÷ '+n4(d.escala)+' = '+princ
      :n4(d.real)+' '+ur+' × '+f+' ÷ '+n4(d.plano)+' '+up+' = '+n4(d.escala);
    $('r-escala').textContent='1 : '+n4(d.escala);
    $('r-plano').textContent=n4(d.plano)+' '+up;
    $('r-real').textContent=n4(d.real)+' '+ur;
    $('r-grande').textContent=met?n4(d.real/1000)+' km':n4(d.real/5280)+' mi';
    var h='<table style="width:100%;border-collapse:collapse"><tbody>';
    [1,2,5,10,20].forEach(function(v){
      h+='<tr><th scope="row" style="text-align:left;padding:.2rem .4rem;font-weight:inherit">'+n4(v)+' '+up+'</th><td class="num" style="text-align:right;padding:.2rem .4rem">'+n4(v*d.escala/f)+' '+ur+'</td></tr>';
    });
    $('g-tabla').innerHTML=h+'</tbody></table>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('r_'+m)+': '+princ;},700);
  }
  ['modo','sistema'].forEach(function(k){$('c-'+k).addEventListener('change',pintar);});
  campos.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
