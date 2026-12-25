(function(){
  var ids=['datos','x0'],voz=null,EJ='1 2\n2 4\n3 5\n4 4\n5 5',ingles=String(CFG.locale).indexOf('en')===0;
  parametrosUrl(ids,[]);
  if($('c-datos').value==='')$('c-datos').value=EJ;
  if($('c-x0').value===''&&location.search.indexOf('x0=')<0)$('c-x0').value='4';
  /* Un par por línea. En inglés la coma separa x e y; en los demás idiomas la coma es el decimal. */
  function leer(t){
    var out=[],l=String(t).split(/\n/),i,p,j,v;
    for(i=0;i<l.length;i++){
      p=l[i].split(ingles?/[\s;,]+/:/[\s;]+/).filter(function(s){return s!=='';});
      if(!p.length)continue;
      if(p.length!==2)return null;
      v=[];
      for(j=0;j<2;j++){if(!/^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(p[j]))return null;v.push(parseFloat(p[j].replace(',','.')));}
      out.push(v);
    }
    return out;
  }
  function num(x){return _formato({maximumFractionDigits:4}).format(Math.abs(x)<5e-5?0:x);}
  function ecuacion(a,b){return 'y = '+num(a)+(b<0&&num(b)!==num(0)?' − ':' + ')+num(Math.abs(b))+'·x';}
  function grafico(D,d,x0){
    var W=360,H=280,p=40,xs=D.map(function(q){return q[0];}),ys=D.map(function(q){return q[1];});
    if(d.prediccion!==null){xs.push(x0);ys.push(d.prediccion);}
    var x1=Math.min.apply(null,xs),x2=Math.max.apply(null,xs),y1=Math.min.apply(null,ys),y2=Math.max.apply(null,ys);
    var mx=(x2-x1)*0.08||1,my=(y2-y1)*0.1||1;x1-=mx;x2+=mx;y1-=my;y2+=my;
    function X(v){return p+(v-x1)/(x2-x1)*(W-p-12);}
    function Y(v){return H-28-(v-y1)/(y2-y1)*(H-40);}
    function f(v){return v.toFixed(1);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'"><defs><clipPath id="rl"><rect x="'+p+'" y="12" width="'+(W-p-12)+'" height="'+(H-40)+'"/></clipPath></defs>';
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-12)+'" y1="'+(H-28)+'" y2="'+(H-28)+'"/><line class="cx-eje" x1="'+p+'" x2="'+p+'" y1="12" y2="'+(H-28)+'"/>';
    h+='<line clip-path="url(#rl)" x1="'+f(X(x1))+'" y1="'+f(Y(d.ordenada+d.pendiente*x1))+'" x2="'+f(X(x2))+'" y2="'+f(Y(d.ordenada+d.pendiente*x2))+'" style="stroke:var(--cx-acento);stroke-width:2.5"/>';
    D.forEach(function(q){h+='<circle cx="'+f(X(q[0]))+'" cy="'+f(Y(q[1]))+'" r="4" style="fill:var(--cx-tinta)"/>';});
    if(d.prediccion!==null)h+='<circle cx="'+f(X(x0))+'" cy="'+f(Y(d.prediccion))+'" r="6" style="fill:none;stroke:var(--cx-acento);stroke-width:2"/>';
    h+='<text class="cx-txt" x="'+p+'" y="'+(H-10)+'">'+escapar(corto(x1+mx))+'</text><text class="cx-txt" x="'+(W-12)+'" y="'+(H-10)+'" text-anchor="end">'+escapar(corto(x2-mx))+'</text>';
    h+='<text class="cx-txt" x="'+(p-5)+'" y="'+f(Y(y1+my)+4)+'" text-anchor="end">'+escapar(corto(y1+my))+'</text><text class="cx-txt" x="'+(p-5)+'" y="'+f(Y(y2-my)+4)+'" text-anchor="end">'+escapar(corto(y2-my))+'</text>';
    $('g-nube').innerHTML=h+'</svg>';
  }
  function pintar(){
    var D=leer($('c-datos').value);
    if(D===null){mostrarError('formato');return;}
    var x0=$('c-x0').value,d=detalle({datos:D,x0:x0});
    if(d.error){mostrarError(d.error==='datos'&&D.length>500?'demasiados':d.error);return;}
    mostrarError('');
    var ec=ecuacion(d.ordenada,d.pendiente),rt=d.r===null?T('r_nd'):num(d.r);
    $('r-principal').textContent=ec;
    $('r-nota').textContent='r = '+rt;
    $('r-r').textContent=rt;$('r-r2').textContent=d.r2===null?T('r_nd'):num(d.r2);
    $('r-b').textContent=num(d.pendiente);$('r-a').textContent=num(d.ordenada);
    $('r-n').textContent=fmt(d.n,0);$('r-mx').textContent=num(d.media_x);$('r-my').textContent=num(d.media_y);
    var fuera=d.prediccion!==null&&(+x0<Math.min.apply(null,D.map(function(q){return q[0];}))||+x0>Math.max.apply(null,D.map(function(q){return q[0];})));
    $('r-p').textContent=d.prediccion===null?'—':num(d.prediccion)+(fuera?' ('+T('extrapola')+')':'');
    grafico(D,d,+x0);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=ec+'; r = '+rt;},700);
  }
  $('c-datos').addEventListener('input',pintar);$('c-x0').addEventListener('input',pintar);
  iniciarCopiar(ids,[]);pintar();
})();
