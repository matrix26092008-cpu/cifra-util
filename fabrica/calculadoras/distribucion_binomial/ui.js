(function(){
  var ids=['n','p','k'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);
  function topeK(){var n=Math.floor(+$('c-n').value);if(n>=1&&n<=1000)$('s-k').max=n;sincronizar('k');}
  ids.forEach(sincronizar);topeK();
  function num(v){return _formato({maximumFractionDigits:6}).format(v);}
  function prob(v){return v>0&&v<1e-6?_formato({notation:'scientific',maximumSignificantDigits:4}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  function grafico(n,p,k,media,dt){
    var lista=probBin(n,p),a=0,b=n;
    if(n>40){a=Math.max(0,Math.min(k,Math.floor(media-4*dt)));b=Math.min(n,Math.max(k,Math.ceil(media+4*dt)));}
    var W=320,H=200,p0=24,m=0,j,cuantos=b-a+1,paso=(W-2*p0)/cuantos;
    for(j=a;j<=b;j++)m=Math.max(m,lista[j]);
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><line class="cx-eje" x1="'+p0+'" x2="'+(W-p0)+'" y1="'+(H-p0)+'" y2="'+(H-p0)+'"/>';
    for(j=a;j<=b;j++){
      var alto=m>0?(H-2*p0)*lista[j]/m:0;
      h+='<rect class="'+(j===k?'cx-a':'cx-b')+'" x="'+(p0+(j-a)*paso+paso*0.1).toFixed(2)+'" y="'+(H-p0-alto).toFixed(2)+'" width="'+(paso*0.8).toFixed(2)+'" height="'+alto.toFixed(2)+'"><title>k = '+j+': '+escapar(prob(lista[j]))+'</title></rect>';
    }
    h+='<text class="cx-txt" x="'+p0+'" y="'+(H-8)+'">'+a+'</text><text class="cx-txt" x="'+(W-p0)+'" y="'+(H-8)+'" text-anchor="end">'+b+'</text>';
    h+='<text class="cx-txt-f" x="'+(p0+(k-a+0.5)*paso).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+(k>a&&k<b?'k = '+k:'')+'</text>';
    h+='<text class="cx-txt" x="'+p0+'" y="'+(p0-8)+'">'+escapar(prob(m))+'</text>';
    $('g-bin').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var k=+e.k;
    $('r-etq').textContent=T('res_k',{k:k});
    $('r-principal').textContent=prob(d.exacta);
    $('r-nota').textContent=T('nota',{k:k,n:+e.n,p:num(+e.p),pc:_formato({maximumFractionDigits:4}).format(100*d.exacta)});
    $('r-acum').textContent=prob(d.como_mucho);$('r-min').textContent=prob(d.al_menos);
    $('r-media').textContent=num(d.media);$('r-var').textContent=num(d.varianza);$('r-dt').textContent=num(d.desviacion);
    grafico(+e.n,+e.p,k,d.media,d.desviacion);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_k',{k:k})+': '+prob(d.exacta);},700);
  }
  ids.forEach(function(k){ligarCampo(k,function(){if(k==='n')topeK();pintar();});});
  iniciarCopiar(ids,[]);pintar();
})();
