(function(){
  var ids=['a','n'],voz=null;
  var SUP='⁰¹²³⁴⁵⁶⁷⁸⁹';
  function ent(x){return _formato({maximumFractionDigits:0,useGrouping:false}).format(x).replace('-','−');}
  function sup(e){return e===1?'':String(e).split('').map(function(c){return SUP[+c];}).join('');}
  function raiz(k,r){
    if(r===1)return ent(k);
    return (k===1?'':(k===-1?'−':ent(k)))+'√'+ent(r);
  }
  function primos(f){return f.length?f.map(function(q){return ent(q[0])+sup(q[1]);}).join(' · '):'1';}
  function tabla(d){
    if(!d.factores.length){$('g-factores').innerHTML='<p class="cx-ayuda">'+escapar(T('sin_primos'))+'</p>';return;}
    var h='<table><thead><tr><th>'+escapar(T('col_primo'))+'</th><th>'+escapar(T('col_exp'))+'</th><th>'+escapar(T('col_fuera'))+'</th><th>'+escapar(T('col_dentro'))+'</th></tr></thead><tbody>';
    d.factores.forEach(function(q){
      var k=Math.floor(q[1]/2);
      h+='<tr><td>'+ent(q[0])+'</td><td>'+q[1]+'</td><td>'+(k?ent(q[0])+sup(k):'—')+'</td><td>'+(q[1]%2?ent(q[0]):'—')+'</td></tr>';
    });
    $('g-factores').innerHTML=h+'</tbody></table>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,n=+e.n,sol=raiz(d.fuera,d.dentro),orig=raiz(a,n);
    if(n===1)orig=(a===1?'':(a===-1?'−':ent(a)))+'√1';
    $('r-principal').textContent=sol;
    $('r-nota').textContent=T(d.exacta?'nota_exacta':(d.simplificable?'nota_simpl':'nota_no'),{o:orig,s:sol});
    $('r-primos').textContent=ent(n)+' = '+primos(d.factores);
    $('r-cuadrado').textContent=ent(d.cuadrado)+' = '+ent(d.factor)+'²';
    var pasos=orig;
    if(d.simplificable){
      var pref=a===1?'':(a===-1?'−':ent(a)+' · ');
      if(!d.exacta)pasos+=' = '+pref+'√('+ent(d.cuadrado)+' · '+ent(d.dentro)+')';
      else pasos+=' = '+pref+'√('+ent(d.factor)+'²)';
      if(a!==1&&a!==-1)pasos+=' = '+ent(a)+' · '+raiz(d.factor,d.dentro);
      pasos+=' = '+sol;
    }else if(d.exacta)pasos+=' = '+sol;
    $('r-pasos').textContent=pasos;
    var exacto=d.exacta;
    $('r-decimal').textContent=(exacto?'= ':'≈ ')+_formato({maximumFractionDigits:6,useGrouping:false}).format(d.valor).replace('-','−');
    tabla(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{o:orig,s:sol});},700);
  }
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
