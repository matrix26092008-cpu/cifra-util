(function(){
  var ids=['p','x'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  /* En inglés la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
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
  function grafico(d,x0){
    var W=640,H=260,ml=10,mr=10,mt=16,mb=28,N=80,ancho=3,i,pts=[],ys=[];
    for(i=0;i<=N;i++){var x=x0-ancho+2*ancho*i/N,y=hornerPol(d.coeficientes,x);pts.push([x,y]);ys.push(y);}
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);
    if(!(hi>lo)){lo-=1;hi+=1;}
    var X=function(x){return ml+(W-ml-mr)*(x-x0+ancho)/(2*ancho);},Y=function(y){return mt+(H-mt-mb)*(hi-y)/(hi-lo);};
    var t=function(x){return d.pendiente*x+d.ordenada;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<defs><clipPath id="g-rec"><rect x="'+ml+'" y="'+(mt-6)+'" width="'+(W-ml-mr)+'" height="'+(H-mt-mb+12)+'"/></clipPath></defs>'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+(H-mb+8)+'" y2="'+(H-mb+8)+'"/>';
    if(lo<0&&hi>0)h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    h+='<g clip-path="url(#g-rec)" fill="none"><polyline style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>'
      +'<line style="stroke:var(--cx-gris);stroke-width:1.5;stroke-dasharray:6 4" x1="'+X(x0-ancho).toFixed(1)+'" y1="'+Y(t(x0-ancho)).toFixed(1)+'" x2="'+X(x0+ancho).toFixed(1)+'" y2="'+Y(t(x0+ancho)).toFixed(1)+'"/></g>'
      +'<circle cx="'+X(x0).toFixed(1)+'" cy="'+Y(d.valor).toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>';
    [x0-ancho,x0,x0+ancho].forEach(function(v,i){h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-6)+'" text-anchor="'+['start','middle','end'][i]+'">'+escapar(n(v))+'</text>';});
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles)e.p=e.p.replace(/,/g,' ');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var x0=+e.x,x=n(x0),dp=pol(d.derivada),tan='y = '+pol([d.pendiente,d.ordenada]);
    $('r-d').textContent='P′(x) = '+dp;
    $('r-nota').textContent='P(x) = '+pol(d.coeficientes);
    $('r-etq-p').textContent='P('+x+')';$('r-vp').textContent=n(d.valor);
    $('r-etq-m').textContent='P′('+x+')';$('r-vm').textContent=n(d.pendiente);
    $('r-tan').textContent=tan;
    grafico(d,x0);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{d:dp,m:n(d.pendiente),t:tan});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
