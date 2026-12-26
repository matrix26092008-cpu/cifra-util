(function(){
  var ids=['p','q','a','b'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);
  /* En los idiomas con punto decimal, la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
  var sep=ingles?', ':'; ';
  function n(v){if(Math.abs(v)<1e-9)v=0;var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sup=['','','²','³','⁴','⁵'];
  function pol(c){
    var s='',g=c.length-1;
    c.forEach(function(v,i){
      if(v===0)return;
      var k=g-i,a=Math.abs(v),m=(a===1&&k>0)?'':n(a),x=k===0?'':'x'+sup[k];
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+m+x;
    });
    return s||'0';
  }
  function grafico(d){
    var cont=$('g-ae'),lo=Math.min(d.a,d.b),hi=Math.max(d.a,d.b);
    if(lo===hi){cont.innerHTML='';return;}
    var W=640,H=280,m=34,N=240,x0=lo-(hi-lo)*0.12,x1=hi+(hi-lo)*0.12,i,min=Infinity,max=-Infinity;
    for(i=0;i<=N;i++){var x=lo+(hi-lo)*i/N;[hornerAE(d.coefs_p,x),hornerAE(d.coefs_q,x)].forEach(function(y){if(y<min)min=y;if(y>max)max=y;});}
    if(max===min){max+=1;min-=1;}
    var h=max-min;min-=h*0.1;max+=h*0.1;
    function X(v){return m+(W-2*m)*(v-x0)/(x1-x0);}
    function Y(v){return 8+(H-40)*(max-Math.max(min-h,Math.min(max+h,v)))/(max-min);}
    function P(c,v){return X(v).toFixed(1)+' '+Y(hornerAE(c,v)).toFixed(1);}
    var area='',cp='',cq='';
    for(i=0;i<=N;i++)area+=(i?'L':'M')+P(d.coefs_p,lo+(hi-lo)*i/N);
    for(i=N;i>=0;i--)area+='L'+P(d.coefs_q,lo+(hi-lo)*i/N);
    for(i=0;i<=N;i++){cp+=(i?'L':'M')+P(d.coefs_p,x0+(x1-x0)*i/N);cq+=(i?'L':'M')+P(d.coefs_q,x0+(x1-x0)*i/N);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{a:n(d.area)}))+'">';
    s+='<defs><clipPath id="ae-recorte"><rect x="0" y="0" width="'+W+'" height="'+(H-24)+'"/></clipPath></defs><g clip-path="url(#ae-recorte)">';
    s+='<path d="'+area+'Z" style="fill:var(--cx-acento);opacity:.25"/>';
    if(min<0&&max>0)s+='<line class="cx-eje" x1="'+m+'" x2="'+(W-m)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    [lo,hi].forEach(function(v){s+='<line x1="'+X(v).toFixed(1)+'" x2="'+X(v).toFixed(1)+'" y1="'+Y(hornerAE(d.coefs_p,v)).toFixed(1)+'" y2="'+Y(hornerAE(d.coefs_q,v)).toFixed(1)+'" stroke="var(--cx-suave)" stroke-width="1.5" stroke-dasharray="4 3"/>';});
    s+='<path d="'+cp+'" style="fill:none;stroke:var(--cx-acento);stroke-width:2.5"/><path d="'+cq+'" style="fill:none;stroke:var(--cx-alerta);stroke-width:2.5"/>';
    d.cortes.forEach(function(v){if(v>=x0&&v<=x1)s+='<circle cx="'+X(v).toFixed(1)+'" cy="'+Y(hornerAE(d.coefs_p,v)).toFixed(1)+'" r="4" style="fill:var(--cx-tinta)"/>';});
    s+='</g>';
    [lo,hi].forEach(function(v){s+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">'+escapar(n(v))+'</text>';});
    cont.innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles){e.p=e.p.replace(/,/g,' ');e.q=e.q.replace(/,/g,' ');}
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-area').textContent=n(d.area);
    $('r-lim').textContent='a = '+n(d.a)+sep+'b = '+n(d.b);
    $('r-int').textContent=n(d.integral);
    $('r-pts').textContent=d.n_cortes?d.cortes.map(function(x){return '('+n(x)+sep+n(hornerAE(d.coefs_p,x))+')';}).join(' · '):'—';
    $('r-nota').textContent=d.n_cortes?T('nota_cortes',{x:d.cortes.map(n).join(sep)}):T('nota_sin_cortes');
    $('r-pol').textContent='P(x) = '+pol(d.coefs_p)+'. Q(x) = '+pol(d.coefs_q);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{a:n(d.area)});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
