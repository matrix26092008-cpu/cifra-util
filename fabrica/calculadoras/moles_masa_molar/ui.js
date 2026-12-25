(function(){
  var ids=['n','m','M'],unis=['um'],MODOS=['n','m','M'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:MODOS[0];}
  var SUP='⁰¹²³⁴⁵⁶⁷⁸⁹';
  function entidades(x){
    var p=x.toExponential(4).split('e'),ex=String(Number(p[1])),s='';
    for(var i=0;i<ex.length;i++)s+=ex[i]==='-'?'⁻':SUP[+ex[i]];
    return _formato({maximumFractionDigits:4}).format(Number(p[0]))+' × 10'+s;
  }
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ajustar(){var m=modo();ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);sincronizar(k);});}
  ajustar();
  function con(k,x){return num(x)+' '+(k==='n'?'mol':k==='M'?'g/mol':$('c-um').value);}
  function grafico(d){
    var W=320,H=200,p=34,x=W-p,y=p,x0=p,y0=H-p,mx=(x0+x)/2,my=(y0+y)/2;
    $('g-mol').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x+'" y2="'+y+'"/>'
      +'<circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+14)+'">'+escapar(con('n',d.n)+' · '+con('m',d.m))+'</text>'
      +'<text class="cx-txt" x="'+x+'" y="'+(y0+16)+'" text-anchor="end">'+escapar('n: '+con('n',2*d.n))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y-10)+'">'+escapar('m: '+con('m',2*d.m))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids.concat(unis));e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T('m_'+m);
    $('r-principal').textContent=con(m,d[m]);
    var nota=T('nota',{N:entidades(d.N)});
    $('r-nota').textContent=nota;
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    $('r-N').textContent=entidades(d.N);
    $('r-formula').textContent=T('formula');
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('m_'+m)+': '+con(m,d[m])+'. '+nota;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
