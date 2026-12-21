(function(){
  var ids=['a','b','c'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function nf(x){return _formato({maximumFractionDigits:4}).format(Math.abs(x)<5e-5?0:x);}
  function signo(x){return x<0?' − ':' + ';}
  function ecuacion(a,b,c){
    var s=(a===1?'':(a===-1?'−':nf(a)))+'x²';
    if(b!==0)s+=signo(b)+(Math.abs(b)===1?'':nf(Math.abs(b)))+'x';
    if(c!==0)s+=signo(c)+nf(Math.abs(c));
    return s+' = 0';
  }
  function parabola(d,a,b,c){
    var W=640,H=270,ml=44,mr=18,mt=16,mb=28,xv=d.vertice_x,i;
    var span=d.n_soluciones>0?Math.max(Math.abs(d.x2-xv),Math.abs(xv-d.x1))*1.7:2.5;
    span=Math.max(span,1e-6*Math.max(1,Math.abs(xv)),1);
    var x0=xv-span,x1=xv+span,pts=[],ymin=0,ymax=0;
    for(i=0;i<=80;i++){var x=x0+(x1-x0)*i/80,y=a*x*x+b*x+c;pts.push([x,y]);if(y<ymin)ymin=y;if(y>ymax)ymax=y;}
    if(d.vertice_y<ymin)ymin=d.vertice_y;if(d.vertice_y>ymax)ymax=d.vertice_y;
    var pad=(ymax-ymin||1)*0.1;ymin-=pad;ymax+=pad;
    function X(x){return ml+(W-ml-mr)*(x-x0)/(x1-x0);}
    function Y(y){return mt+(H-mt-mb)*(ymax-y)/(ymax-ymin);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(0>=ymin&&0<=ymax)s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    if(0>=x0&&0<=x1)s+='<line class="cx-eje" x1="'+X(0).toFixed(1)+'" x2="'+X(0).toFixed(1)+'" y1="'+mt+'" y2="'+(H-mb)+'"/>';
    s+='<line class="cx-lb" x1="'+X(xv).toFixed(1)+'" x2="'+X(xv).toFixed(1)+'" y1="'+mt+'" y2="'+(H-mb)+'"/>';
    s+='<polyline class="cx-la" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>';
    s+='<circle class="cx-c" cx="'+X(xv).toFixed(1)+'" cy="'+Y(d.vertice_y).toFixed(1)+'" r="4.5"/>';
    s+='<text class="cx-txt" x="'+(X(xv)+8).toFixed(1)+'" y="'+(Y(d.vertice_y)+(a>0?16:-8)).toFixed(1)+'">'+escapar(T('vertice_corto')+' ('+nf(xv)+'; '+nf(d.vertice_y)+')')+'</text>';
    if(d.n_soluciones>0){
      [d.x1,d.x2].forEach(function(r,k){
        if(k===1&&d.n_soluciones===1)return;
        s+='<circle class="cx-a" cx="'+X(r).toFixed(1)+'" cy="'+Y(0).toFixed(1)+'" r="5.5"/>';
        s+='<text class="cx-txt-f" x="'+X(r).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+escapar(nf(r))+'</text>';
      });
    }
    $('g-parabola').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,n=d.n_soluciones,txt;
    $('r-etq').textContent=T(n===2?'res_dos':(n===1?'res_una':'res_ninguna'));
    if(n===2)txt='x₁ = '+nf(d.x1)+'  ·  x₂ = '+nf(d.x2);
    else if(n===1)txt='x = '+nf(d.x1);
    else txt='x = '+nf(d.parte_real)+' ± '+nf(d.parte_imaginaria)+'i';
    $('r-principal').textContent=txt;
    $('r-nota').textContent=T('nota_ecuacion',{eq:ecuacion(a,b,c)});
    $('r-disc').textContent=nf(d.discriminante);
    $('r-vertice').textContent='('+nf(d.vertice_x)+'; '+nf(d.vertice_y)+')';
    $('r-vieta').textContent=nf(-b/a)+' / '+nf(c/a);
    parabola(d,a,b,c);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=n===0?T('voz_ninguna'):(n===1?T('voz_una',{x:nf(d.x1)}):T('voz_dos',{x1:nf(d.x1),x2:nf(d.x2)}));},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
