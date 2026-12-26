(function(){
  var ids=['p','k'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);
  function num(v){return _formato({maximumFractionDigits:6}).format(v);}
  function prob(v){return v>0&&v<1e-6?_formato({notation:'scientific',maximumSignificantDigits:4}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  function grafico(p,k){
    var n=30,a=k>n?k-n+1:1,b=a+n-1,W=320,H=200,p0=24,paso=(W-2*p0)/n,j,v;
    var m=Math.pow(1-p,a-1)*p;
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><line stroke="var(--cx-suave)" x1="'+p0+'" x2="'+(W-p0)+'" y1="'+(H-p0)+'" y2="'+(H-p0)+'"/>';
    for(j=a;j<=b;j++){
      v=Math.pow(1-p,j-1)*p;
      var alto=m>0?(H-2*p0)*v/m:0;
      h+='<rect class="'+(j===k?'cx-a':'cx-b')+'" x="'+(p0+(j-a)*paso+paso*0.1).toFixed(2)+'" y="'+(H-p0-alto).toFixed(2)+'" width="'+(paso*0.8).toFixed(2)+'" height="'+alto.toFixed(2)+'"><title>k = '+j+': '+escapar(prob(v))+'</title></rect>';
    }
    h+='<text class="cx-txt" x="'+p0+'" y="'+(H-8)+'">'+a+'</text><text class="cx-txt" x="'+(W-p0)+'" y="'+(H-8)+'" text-anchor="end">'+b+'</text>';
    if(k>a+1&&k<b-1)h+='<text class="cx-txt-f" x="'+(p0+(k-a+0.5)*paso).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">k = '+k+'</text>';
    h+='<text class="cx-txt" x="'+p0+'" y="'+(p0-8)+'">'+escapar(prob(m))+'</text>';
    $('g-geo').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var k=+e.k;
    $('r-etq').textContent=T('res_k',{k:k});
    $('r-principal').textContent=prob(d.exacta);
    $('r-nota').textContent=T('nota',{k:k,p:num(+e.p),pc:_formato({maximumFractionDigits:4}).format(100*d.exacta)});
    $('r-acum').textContent=prob(d.como_mucho);$('r-min').textContent=prob(d.al_menos);
    $('r-media').textContent=num(d.media);$('r-fr').textContent=num(d.fracasos_media);
    $('r-var').textContent=num(d.varianza);$('r-dt').textContent=num(d.desviacion);
    grafico(+e.p,k);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_k',{k:k})+': '+prob(d.exacta);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
