(function(){
  var voz=null,PCT=CFG.pct!==undefined?CFG.pct:' %';
  if(CFG.numero&&$('c-numero').value==='')$('c-numero').value=CFG.numero;
  iniciarCampo('cifras');parametrosUrl(['numero','cifras'],['modo']);sincronizar('cifras');
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'significativas';}
  function dec(){return _formato({}).formatToParts(1.5).filter(function(p){return p.type==='decimal';})[0].value;}
  function texto(s){return String(s).replace('-','−').replace('.',dec());}
  /* los errores son pequeños: hasta 6 cifras, y potencias de 10 si no llegan a 0,000001 */
  function num(v){
    var a=Math.abs(v);if(a===0)return '0';
    if(a<1e-6||a>=1e12){var p=v.toExponential(5).split('e');return texto(String(+p[0]))+' × 10'+sup(+p[1]);}
    return _formato({maximumSignificantDigits:6,useGrouping:false}).format(v).replace('-','−');
  }
  function sup(n){return String(n).split('').map(function(c){return c==='-'?'⁻':'⁰¹²³⁴⁵⁶⁷⁸⁹'.charAt(+c);}).join('');}
  function tabla(e){
    var sig=e.modo==='significativas',ini=sig?1:0,h='<table><thead><tr><th>'+escapar(T(sig?'col_sig':'col_dec'))+'</th><th>'+escapar(T('col_red'))+'</th><th>'+escapar(T('res_abs'))+'</th></tr></thead><tbody>';
    for(var n=ini;n<ini+6;n++){
      var d=detalle({numero:e.numero,modo:e.modo,cifras:n});if(d.error)continue;
      var el=n===+e.cifras,a=el?'<b>':'',b=el?'</b>':'';
      h+='<tr><td>'+a+n+b+'</td><td>'+a+escapar(texto(d.texto))+b+'</td><td>'+a+escapar(num(d.error_absoluto))+b+'</td></tr>';
    }
    $('g-tabla').innerHTML=h+'</tbody></table>';
  }
  function pintar(){
    var m=modo(),e={numero:$('c-numero').value,cifras:$('c-cifras').value,modo:m};
    $('e-cifras').textContent=T(m==='significativas'?'cifras_sig':'cifras_dec');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=texto(d.texto);
    $('r-nota').textContent=T(d.sentido>0?'nota_exceso':(d.sentido<0?'nota_defecto':'nota_exacto'));
    $('r-abs').textContent=num(d.error_absoluto);
    $('r-rel').textContent=d.error_relativo===null?T('sin_relativo'):num(d.error_relativo)+' ('+num(d.error_porcentual)+PCT+')';
    $('r-cota').textContent=num(d.cota);
    $('r-cient').textContent=d.mantisa==='0'?'0':texto(d.mantisa)+' × 10'+sup(d.exponente);
    tabla(e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:texto(d.texto),a:num(d.error_absoluto)});},700);
  }
  $('c-numero').addEventListener('input',pintar);
  ligarCampo('cifras',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(['numero','cifras'],['modo']);pintar();
})();
