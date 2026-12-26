(function(){
  var ids=['m1','a1','m2','a2','m3','a3','m4','a4'],voz=null;
  ids.forEach(iniciarCampo);
  /* Un enlace con datos sustituye el ejemplo entero, no se mezcla con él */
  try{var p=new URLSearchParams(location.search);if(ids.some(function(k){return p.has(k);}))ids.forEach(function(k){$('c-'+k).value='';});}catch(e){}
  parametrosUrl(ids);
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function grafico(e,media){
    var W=320,x0=78,an=W-x0-62,y=6,h='',i;
    for(i=1;i<=4;i++){
      if(e['m'+i]===''||e['a'+i]==='')continue;
      var a=Number(e['a'+i]),w=a/100*an;
      h+='<text class="cx-txt-f" x="0" y="'+(y+14)+'">'+escapar(num(Number(e['m'+i])))+' u</text><rect class="cx-a" x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3" stroke="var(--cx-suave)"/><text class="cx-txt" x="'+(x0+w+6).toFixed(1)+'" y="'+(y+14)+'">'+escapar(num(a))+(CFG.locale.slice(0,2)==='en'?'%':' %')+'</text>';
      y+=30;
    }
    $('g-ma').innerHTML='<svg viewBox="0 0 '+W+' '+(y+2)+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.resultado)+' u';
    $('r-n').textContent=String(d.n_isotopos);
    $('r-suma').textContent=num(d.suma_abundancias)+(CFG.locale.slice(0,2)==='en'?'%':' %');
    grafico(e,d.resultado);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-principal').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
