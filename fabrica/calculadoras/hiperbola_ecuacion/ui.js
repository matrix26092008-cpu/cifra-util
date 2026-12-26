(function(){
  var ids=['eje','h','k','a','b'],voz=null;
  ['h','k','a','b'].forEach(iniciarCampo);parametrosUrl(ids);
  if(!$('c-eje').value)$('c-eje').value='x';
  function n(v){if(Math.abs(v)<1e-10)v=0;var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sep=(1.5).toLocaleString(CFG.locale).indexOf(',')>=0?'; ':', ';
  function punto(x,y){return '('+n(x)+sep+n(y)+')';}
  function resta(v,c){return c===0?v:'('+v+(c<0?' + ':' − ')+n(Math.abs(c))+')';}
  function recta(m,q){var s='y = '+(m===1?'':m===-1?'−':n(m))+'x';if(q!==0)s+=(q<0?' − ':' + ')+n(Math.abs(q));return s;}
  function grafico(d,h,k,hor,etq){
    var S=300,R=Math.max(d.c*1.6,d.a*2.2),C=S/2;
    function P(dx,dy){return (C+dx/R*(C-12)).toFixed(1)+' '+(C-dy/R*(C-12)).toFixed(1);}
    var s='<svg viewBox="0 0 '+S+' '+S+'" role="img" aria-label="'+escapar(etq)+'" style="max-width:340px">';
    var m=d.pendiente,L=R/Math.max(1,m);
    s+='<path d="M'+P(-L,-m*L)+'L'+P(L,m*L)+'M'+P(-L,m*L)+'L'+P(L,-m*L)+'" style="fill:none;stroke:var(--cx-suave);stroke-width:1.2;stroke-dasharray:5 4"/>';
    /* rama: distancia a sobre el eje focal y b·sinh sobre el otro */
    var tmax=Math.min(Math.acosh(R/d.a),Math.asinh(R/d.b)),i,t,signo;
    for(signo=-1;signo<=1;signo+=2){
      var ruta='';
      for(i=0;i<=120;i++){
        t=-tmax+2*tmax*i/120;
        var u=signo*d.a*Math.cosh(t),v=d.b*Math.sinh(t);
        ruta+=(i?'L':'M')+(hor?P(u,v):P(v,u));
      }
      s+='<path d="'+ruta+'" style="fill:none;stroke:var(--cx-acento);stroke-width:2.5"/>';
    }
    s+='<circle cx="'+C+'" cy="'+C+'" r="2.5" style="fill:var(--cx-suave)"/>';
    [[-d.c,'F₁'],[d.c,'F₂']].forEach(function(f){
      var xy=(hor?P(f[0],0):P(0,f[0])).split(' ');
      s+='<circle cx="'+xy[0]+'" cy="'+xy[1]+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+(+xy[0]+6)+'" y="'+(+xy[1]-7)+'">'+f[1]+'</text>';
    });
    $('g-hi').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var h=+e.h,k=+e.k,hor=e.eje==='x',focos=punto(d.f1x,d.f1y)+' · '+punto(d.f2x,d.f2y);
    $('r-principal').textContent=n(d.excentricidad);
    $('r-nota').textContent='e = c/a = '+n(d.c)+' / '+n(d.a);
    $('r-c').textContent=n(d.c);
    $('r-vert').textContent=punto(d.v1x,d.v1y)+' · '+punto(d.v2x,d.v2y);
    $('r-focos').textContent=focos;
    $('r-asin').textContent=recta(d.pendiente,d.n1)+' · '+recta(-d.pendiente,d.n2);
    var tx=resta('x',h)+'²/',ty=resta('y',k)+'²/';
    $('r-ec').textContent=(hor?tx:ty)+n(d.a)+'² − '+(hor?ty:tx)+n(d.b)+'² = 1';
    $('r-dif').textContent=n(d.diferencia);
    grafico(d,h,k,hor,T('graf_aria',{f:focos,e:n(d.excentricidad)}));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{e:n(d.excentricidad),f:focos});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
