(function(){
  var ids=['p'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  /* En inglés la coma también separa coeficientes */
  var ingles=String(CFG.locale).slice(0,2)==='en';
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  var sup=['','','²','³'];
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
  function punto(x,y){return x===null?T('ninguno'):'('+n(x)+' ; '+n(y)+')';}
  /* Intervalos en los que el signo de P' es s; en un punto crítico sin cambio de signo no se corta */
  function intervalos(d,s){
    var cortes=d.n_criticos===2?[d.x_c1,d.x_c2]:(d.n_criticos===1&&d.n_extremos===1?[d.x_c1]:[]);
    var signos=d.n_criticos===1&&d.n_extremos===0?[d.tramos[0]]:d.tramos,r=[];
    signos.forEach(function(t,i){
      if(t!==s)return;
      r.push('('+(i===0?'−∞':n(cortes[i-1]))+' ; '+(i===cortes.length?'+∞':n(cortes[i]))+')');
    });
    return r.length?r.join(' ∪ '):T('ninguno');
  }
  function grafico(d){
    var W=640,H=260,ml=10,mr=10,mt=16,mb=28,N=120,i,pts=[],ys=[];
    var a=d.x_c1===null?0:d.x_c1,b=d.x_c2===null?a:d.x_c2,sep=b-a;
    var centro=(a+b)/2,ancho=sep>0?sep*1.15:3;
    for(i=0;i<=N;i++){var x=centro-ancho+2*ancho*i/N,y=hornerExt(d.coeficientes,x);pts.push([x,y]);ys.push(y);}
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);
    if(!(hi>lo)){lo-=1;hi+=1;}
    var X=function(x){return ml+(W-ml-mr)*(x-centro+ancho)/(2*ancho);},Y=function(y){return mt+(H-mt-mb)*(hi-y)/(hi-lo);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+(H-mb+8)+'" y2="'+(H-mb+8)+'"/>';
    if(lo<0&&hi>0)h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    h+='<polyline fill="none" style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>';
    [[d.x_c1,d.y_c1],[d.x_c2,d.y_c2]].forEach(function(p){
      if(p[0]===null)return;
      h+='<line stroke="var(--cx-suave)" stroke-dasharray="4 3" x1="'+X(p[0]).toFixed(1)+'" x2="'+X(p[0]).toFixed(1)+'" y1="'+Y(p[1]).toFixed(1)+'" y2="'+(H-mb+8)+'"/>'
        +'<circle cx="'+X(p[0]).toFixed(1)+'" cy="'+Y(p[1]).toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>'
        +'<text class="cx-txt" x="'+X(p[0]).toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">'+escapar(n(p[0]))+'</text>';
    });
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(ingles)e.p=e.p.replace(/,/g,' ');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=n(d.n_extremos);
    $('r-nota').textContent='P(x) = '+pol(d.coeficientes);
    var max=punto(d.x_max,d.y_max),min=punto(d.x_min,d.y_min);
    $('r-max').textContent=max;$('r-min').textContent=min;
    $('r-crece').textContent=intervalos(d,1);
    $('r-decrece').textContent=intervalos(d,-1);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{max:max,min:min});},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
