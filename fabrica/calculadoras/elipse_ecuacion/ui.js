(function(){
  var ids=['h','k','p','q'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sep=(1.5).toLocaleString(CFG.locale).indexOf(',')>=0?'; ':', ';
  function punto(x,y){return '('+n(x)+sep+n(y)+')';}
  function termino(v,c){return c===0?v+'²':'('+v+(c<0?' + ':' − ')+n(Math.abs(c))+')²';}
  function grafico(h,k,p,q,d,etq){
    var S=300,m=24,R=d.a*1.15;
    function X(v){return S/2+(v-h)/R*(S/2-m);}
    function Y(v){return S/2-(v-k)/R*(S/2-m);}
    function f(v){return v.toFixed(1);}
    var s='<svg viewBox="0 0 '+S+' '+S+'" role="img" aria-label="'+escapar(etq)+'" style="max-width:340px">';
    var ex=p/R*(S/2-m),ey=q/R*(S/2-m),C=S/2;
    s+='<line x1="'+f(C-ex)+'" y1="'+C+'" x2="'+f(C+ex)+'" y2="'+C+'" stroke="var(--cx-suave)" stroke-width="1" stroke-dasharray="5 4"/>';
    s+='<line x1="'+C+'" y1="'+f(C-ey)+'" x2="'+C+'" y2="'+f(C+ey)+'" stroke="var(--cx-suave)" stroke-width="1" stroke-dasharray="5 4"/>';
    s+='<ellipse cx="'+C+'" cy="'+C+'" rx="'+f(ex)+'" ry="'+f(ey)+'" fill="none" stroke="var(--cx-acento)" stroke-width="2.5"/>';
    s+='<circle cx="'+C+'" cy="'+C+'" r="2.5" style="fill:var(--cx-suave)"/>';
    var focos=d.c>0?[[d.f1x,d.f1y,'F₁'],[d.f2x,d.f2y,'F₂']]:[[h,k,'F']];
    focos.forEach(function(t){s+='<circle cx="'+f(X(t[0]))+'" cy="'+f(Y(t[1]))+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(X(t[0])+6)+'" y="'+f(Y(t[1])-7)+'">'+t[2]+'</text>';});
    $('g-el').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var h=+e.h,k=+e.k,p=+e.p,q=+e.q;
    var focos=d.c>0?punto(d.f1x,d.f1y)+' · '+punto(d.f2x,d.f2y):punto(h,k);
    $('r-principal').textContent=n(d.excentricidad);
    $('r-nota').textContent='e = c/a = '+n(d.c)+' / '+n(d.a)+(d.c===0?'. '+T('circulo'):'');
    $('r-ejes').textContent='a = '+n(d.a)+sep+'b = '+n(d.b);
    $('r-c').textContent=n(d.c);
    $('r-focos').textContent=focos;
    $('r-ec').textContent=termino('x',h)+'/'+n(p)+'² + '+termino('y',k)+'/'+n(q)+'² = 1';
    $('r-suma').textContent=n(d.suma);
    grafico(h,k,p,q,d,T('graf_aria',{f:focos,e:n(d.excentricidad)}));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{e:n(d.excentricidad),f:focos});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
