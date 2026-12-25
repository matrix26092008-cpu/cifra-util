(function(){
  var ids=['a','a2','b'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function nf(x){return _formato({maximumSignificantDigits:7}).format(x);}
  /* Configuración de Tales: dos semirrectas desde O y dos rectas paralelas. El ángulo del dibujo es solo ilustrativo. */
  function dibujo(e,d){
    var W=640,H=240,a=+e.a,a2=+e.a2,b=+e.b,b2=d.b2,c=Math.cos(0.7),s=Math.sin(0.7);
    var ancho=Math.max(a,a2,b*c,b2*c),alto=Math.max(b,b2)*s,k=Math.min(540/ancho,170/alto),x0=50,y0=205;
    function X(v){return (x0+v*k).toFixed(1);}function Y(v){return (y0-v*k).toFixed(1);}
    function tri(p,q,clase){return '<polygon class="'+clase+'" fill-opacity="0.35" points="'+x0+','+y0+' '+X(p)+','+y0+' '+X(q*c)+','+Y(q*s)+'"/>';}
    function marca(x,y,t){return '<text class="cx-txt-f" x="'+x+'" y="'+y+'" text-anchor="middle">'+t+'</text>';}
    var g=a2>=a?tri(a2,b2,'cx-b')+tri(a,b,'cx-a'):tri(a,b,'cx-a')+tri(a2,b2,'cx-b');
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+g;
    h+=marca(x0-12,y0+5,'O')+marca(X(a),y0+18,'a')+(Math.abs(a2-a)*k>16?marca(X(a2),y0+18,'a′'):'');
    h+=marca((+X(b*c)-10).toFixed(1),(+Y(b*s)-6).toFixed(1),'b')+(Math.abs(b2-b)*k>20?marca((+X(b2*c)-10).toFixed(1),(+Y(b2*s)-6).toFixed(1),'b′'):'');
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.b2)+'<small> '+T('uni')+'</small>';
    $('r-nota').textContent=T('nota',{a:nf(+e.a),a2:nf(+e.a2),b:nf(+e.b),x:nf(d.b2)});
    $('r-k').textContent=nf(d.k);$('r-k2').textContent=nf(d.k2);$('r-k3').textContent=nf(d.k3);
    dibujo(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{x:nf(d.b2),k:nf(d.k)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
