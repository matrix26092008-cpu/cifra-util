(function(){
  var ids=['p','x1','x2'],voz=null;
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
  function grafico(d,x1,x2){
    var W=640,H=260,ml=10,mr=10,mt=16,mb=28,N=120,i,pts=[],ys=[];
    var a=Math.min(x1,x2),b=Math.max(x1,x2),h0=b-a,xa=a-h0/4,xb=b+h0/4;
    for(i=0;i<=N;i++){var x=xa+(xb-xa)*i/N,y=hornerTvm(d.coeficientes,x);pts.push([x,y]);ys.push(y);}
    ys.push(d.f1,d.f2);
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);
    if(!(hi>lo)){lo-=1;hi+=1;}
    var X=function(x){return ml+(W-ml-mr)*(x-xa)/(xb-xa);},Y=function(y){return mt+(H-mt-mb)*(hi-y)/(hi-lo);};
    var t=function(x){return d.f1+d.tasa*(x-x1);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<defs><clipPath id="g-sec"><rect x="'+ml+'" y="'+(mt-6)+'" width="'+(W-ml-mr)+'" height="'+(H-mt-mb+12)+'"/></clipPath></defs>'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+(H-mb+8)+'" y2="'+(H-mb+8)+'"/>';
    if(lo<0&&hi>0)h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    h+='<g clip-path="url(#g-sec)" fill="none"><polyline style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>'
      +'<line style="stroke:var(--cx-gris);stroke-width:1.5;stroke-dasharray:6 4" x1="'+X(xa).toFixed(1)+'" y1="'+Y(t(xa)).toFixed(1)+'" x2="'+X(xb).toFixed(1)+'" y2="'+Y(t(xb)).toFixed(1)+'"/></g>'
      +'<circle cx="'+X(x1).toFixed(1)+'" cy="'+Y(d.f1).toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>'
      +'<circle cx="'+X(x2).toFixed(1)+'" cy="'+Y(d.f2).toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>';
    [a,b].forEach(function(v,i){h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-6)+'" text-anchor="'+['start','end'][i]+'">'+escapar(n(v))+'</text>';});
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles)e.p=e.p.replace(/,/g,' ');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var x1=+e.x1,x2=+e.x2,sec='y = '+pol([d.tasa,d.ordenada]);
    $('r-d').textContent=n(d.tasa);
    $('r-nota').textContent='f(x) = '+pol(d.coeficientes);
    $('r-etq-1').textContent='f('+n(x1)+')';$('r-v1').textContent=n(d.f1);
    $('r-etq-2').textContent='f('+n(x2)+')';$('r-v2').textContent=n(d.f2);
    $('r-coc').textContent=n(d.dy)+' / '+(d.dx<0?'('+n(d.dx)+')':n(d.dx));
    $('r-sec').textContent=sec;
    grafico(d,x1,x2);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{m:n(d.tasa),s:sec});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
