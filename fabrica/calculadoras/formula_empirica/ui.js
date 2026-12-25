(function(){
  var ids=['um','el1','v1','el2','v2','el3','v3','el4','v4','el5','v5','M'],voz=null;
  parametrosUrl(ids);
  function f(x,d){return _formato({minimumFractionDigits:d,maximumFractionDigits:d}).format(x);}
  function n4(x){return _formato({maximumFractionDigits:4}).format(x);}
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=d.empirica;
    var nota=d.n?T('nota_mol',{f:d.molecular,n:n4(d.n)}):T('nota_emp');
    $('r-nota').textContent=nota;
    $('r-me').textContent=f(d.Me,3)+' g/mol';
    $('r-k').textContent=n4(d.k);
    $('r-molecular').textContent=d.n?d.molecular:T('sin_M');
    var u=$('c-um').value==='pct'?' %':' g';
    $('r-tabla').innerHTML=d.comp.map(function(c){
      return '<tr><th scope="row" style="text-align:left">'+escapar(c.el)+'</th><td>'+n4(c.v)+u+'</td><td>'+n4(c.peso)+'</td><td>'+f(c.mol,4)+'</td><td>'+f(c.razon,3)+'</td><td>'+n4(c.sub)+'</td></tr>';
    }).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+d.empirica+'. '+nota;},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
