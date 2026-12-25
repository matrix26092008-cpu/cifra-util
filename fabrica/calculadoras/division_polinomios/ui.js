(function(){
  var ids=['p','d','x'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  /* En los idiomas con punto decimal, la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
  function limpiar(s){return ingles?s.replace(/,/g,' '):s;}
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sup=['','','²','³','⁴','⁵','⁶'];
  function pol(c){
    var s='',g=c.length-1;
    c.forEach(function(v,i){
      if(v===0)return;
      var k=g-i,a=Math.abs(v),m=(a===1&&k>0)?'':n(a),x=k===0?'':'x'+sup[k];
      if(m&&x&&m.indexOf('E')>=0)m='('+m+')';
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+m+x;
    });
    return s||'0';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.p=limpiar(e.p);e.d=limpiar(e.d);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var x=n(+e.x),q=pol(d.cociente),r=pol(d.resto);
    $('r-q').textContent=q;$('r-r').textContent=r;
    $('r-nota').textContent='P(x) = '+pol(d.dividendo)+'; D(x) = '+pol(d.divisor)+(d.raiz===null?'':'. '+T('nota_resto',{a:n(d.raiz),r:r}));
    ['p','d','q','r'].forEach(function(k){$('r-etq-'+k).textContent=k.toUpperCase()+'('+x+')';$('r-v'+k).textContent=n(k==='p'?d.resultado:d['valor_'+k]);});
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{q:q,r:r});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
