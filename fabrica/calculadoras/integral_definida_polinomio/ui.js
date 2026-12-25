(function(){
  var ids=['p','a','b'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);
  /* En los idiomas con punto decimal, la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
  function n(v){if(Math.abs(v)<1e-10)v=0;var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sup=['','','²','³','⁴','⁵','⁶'];
  function pol(c){
    var s='',g=c.length-1;
    c.forEach(function(v,i){
      if(v===0)return;
      var k=g-i,a=Math.abs(v),m=(a===1&&k>0)?'':n(a),x=k===0?'':'x'+sup[k];
      s+=(s?(v<0?' − ':' + '):(v<0?'−':''))+m+x;
    });
    return s||'0';
  }
  function grafico(d,a,b){
    var cont=$('g-curva'),lo=Math.min(a,b),hi=Math.max(a,b);
    if(lo===hi){cont.innerHTML='';return;}
    var W=640,H=260,m=34,N=240,x0=lo-(hi-lo)*0.12,x1=hi+(hi-lo)*0.12,i,min=0,max=0;
    for(i=0;i<=N;i++){var y=hornerPol(d.coefs,lo+(hi-lo)*i/N);if(y<min)min=y;if(y>max)max=y;}
    if(max===min)max=1;
    var h=max-min;min-=h*0.08;max+=h*0.08;
    function X(x){return m+(W-2*m)*(x-x0)/(x1-x0);}
    function Y(y){return 10+(H-40)*(max-Math.max(min-h,Math.min(max+h,y)))/(max-min);}
    function P(x){return X(x).toFixed(1)+' '+Y(hornerPol(d.coefs,x)).toFixed(1);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var pts=[lo].concat(d.cortes,[hi]);
    for(var t=0;t+1<pts.length;t++){
      var u=pts[t],v=pts[t+1],ruta='M'+X(u).toFixed(1)+' '+Y(0).toFixed(1);
      for(i=0;i<=80;i++)ruta+='L'+P(u+(v-u)*i/80);
      ruta+='L'+X(v).toFixed(1)+' '+Y(0).toFixed(1)+'Z';
      s+='<path d="'+ruta+'" style="fill:var('+(hornerPol(d.coefs,(u+v)/2)<0?'--cx-alerta':'--cx-acento')+');opacity:.35"/>';
    }
    var curva='';for(i=0;i<=N;i++)curva+=(i?'L':'M')+P(x0+(x1-x0)*i/N);
    s+='<line class="cx-eje" x1="'+m+'" x2="'+(W-m)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    s+='<svg x="0" y="0" width="'+W+'" height="'+(H-24)+'" viewBox="0 0 '+W+' '+(H-24)+'"><path d="'+curva+'" style="fill:none;stroke:var(--cx-tinta);stroke-width:2"/></svg>';
    [lo,hi].forEach(function(x){s+='<line class="cx-eje" x1="'+X(x).toFixed(1)+'" x2="'+X(x).toFixed(1)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(hornerPol(d.coefs,x)).toFixed(1)+'"/><text class="cx-txt" x="'+X(x).toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">'+escapar(n(x))+'</text>';});
    cont.innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles)e.p=e.p.replace(/,/g,' ');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-int').textContent=n(d.resultado);$('r-area').textContent=n(d.area);
    $('r-pos').textContent=n(d.positiva);$('r-neg').textContent=n(d.negativa);
    $('r-fa').textContent=n(d.Fa);$('r-fb').textContent=n(d.Fb);$('r-med').textContent=n(d.valor_medio);
    var sep=ingles?', ':'; ';
    $('r-nota').textContent=d.n_cortes?T('nota_cortes',{x:d.cortes.map(n).join(sep)}):T('nota_sin_cortes');
    $('r-prim').textContent='P(x) = '+pol(d.coefs)+'. F(x) = '+pol(d.primitiva);
    grafico(d,+e.a,+e.b);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{i:n(d.resultado),a:n(d.area)});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
