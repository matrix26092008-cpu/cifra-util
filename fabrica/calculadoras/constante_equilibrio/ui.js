(function(){
  var ids=['a','b','c','d','ca','cb','cc','cd','k'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'kc';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function num(x){var a=Math.abs(x);return _formato(a>=1e7||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:4}:{maximumSignificantDigits:5}).format(x);}
  function unidad(dn){
    if(CFG.sin_unidad||dn===0)return T('sin_unidad');
    if(dn===1)return 'mol/L';
    var sup={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻'};
    return '(mol/L)'+String(dn).split('').map(function(c){return sup[c];}).join('');
  }
  function grafico(q,k){
    var W=320,H=96,x0=34,an=W-x0-70,max=Math.max(q,k);
    function barra(y,et,v,cl){var w=max>0?v/max*an:0;return '<text class="cx-txt-f" x="0" y="'+(y+14)+'">'+et+'</text><rect class="'+cl+'" x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3" stroke="var(--cx-suave)"/><text class="cx-txt" x="'+(x0+w+6).toFixed(1)+'" y="'+(y+14)+'">'+escapar(num(v))+'</text>';}
    $('g-kc').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'+barra(8,CFG.sim_q||'Q',q,'cx-a')+barra(48,CFG.sim_k||'Kc',k,'cx-b')+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    $('f-k').classList.toggle('cx-oculto',m!=='q');
    ['a','b','c','d'].forEach(function(n){$('f-c'+n).classList.toggle('cx-oculto',$('c-'+n).value!==''&&Number($('c-'+n).value)===0);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var sq=CFG.sim_q||'Q',sk=CFG.sim_k||'Kc',et=m==='q'?sq:sk;
    $('r-etq').textContent=T(m==='q'?'res_q':'res_kc');
    $('r-principal').textContent=et+' = '+num(d.resultado);
    $('r-nota').textContent=m==='q'?T(d.sentido>0?'sentido_derecha':d.sentido<0?'sentido_izquierda':'sentido_equilibrio'):T('nota_kc');
    $('r-num').textContent=num(d.numerador);
    $('r-den').textContent=num(d.denominador);
    $('r-dn').textContent=String(d.delta_n);
    $('r-uni').textContent=unidad(d.delta_n);
    $('g-caja').classList.toggle('cx-oculto',m!=='q');
    if(m==='q')grafico(d.resultado,Number(e.k));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=et+' = '+num(d.resultado)+'. '+$('r-nota').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
