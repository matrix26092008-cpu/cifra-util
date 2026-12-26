(function(){
  var ids=['base','a','b','k','c','d'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  function num(v){return n(v).replace('-','−');}
  function par(v){return v<0?'('+num(v)+')':num(v);}
  function mas(v){return v===0?'':(v<0?' − ':' + ')+n(Math.abs(v));}
  function ajustar(){$('b-b').classList.toggle('cx-oculto',$('c-base').value==='e');}
  function grafico(e,d){
    var a=+e.a,c=+e.c,dd=+e.d,k=+e.k,lnb=d.ln_b,x0=d.x===null?0:d.x,anc=Math.min(3/Math.abs(k*lnb),1e12),W=640,H=260,m=14,mb=34,N=90,i,pts=[],ys=[dd,c];
    for(i=0;i<=N;i++){var x=x0-anc+2*anc*i/N,y=a*Math.exp(k*x*lnb)+c;pts.push([x,y]);ys.push(y);}
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);
    if(!isFinite(lo)||!isFinite(hi)||!(hi-lo>0)){$('g-fig').innerHTML='';return;}
    var X=function(x){return m+(W-2*m)*(x-x0+anc)/(2*anc);},Y=function(y){return m+(H-m-mb)*(hi-y)/(hi-lo);};
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(lo<0&&hi>0)s+='<line class="cx-eje" x1="'+m+'" x2="'+(W-m)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    s+='<line x1="'+m+'" x2="'+(W-m)+'" y1="'+Y(dd).toFixed(1)+'" y2="'+Y(dd).toFixed(1)+'" style="stroke:var(--cx-suave);stroke-width:2.5;stroke-dasharray:8 6"/>'
      +'<polyline fill="none" style="stroke:var(--cx-acento);stroke-width:3" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>';
    if(d.x!==null)s+='<circle cx="'+X(d.x).toFixed(1)+'" cy="'+Y(dd).toFixed(1)+'" r="6" style="fill:var(--cx-acento)"/>';
    [x0-anc,x0,x0+anc].forEach(function(v,i){s+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-8)+'" text-anchor="'+['start','middle','end'][i]+'">x = '+escapar(num(v))+'</text>';});
    $('g-fig').innerHTML=s+'</svg><p class="cx-ayuda">'+escapar(T('leyenda'))+'</p>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);$('r-voz').textContent='';clearTimeout(voz);return;}
    mostrarError('');
    var a=+e.a,c=+e.c,dd=+e.d,k=+e.k,es=e.base==='e',b=es?'e':num(+e.b),ex=(k===1?'':(k===-1?'−':num(k)+'·'))+'x';
    var pot=b+'^'+(ex==='x'?ex:'('+ex+')'),res,nota,lg=es?'ln':'log_'+b;
    $('r-p1').textContent=(a===1?'':(a===-1?'−':num(a)+'·'))+pot+mas(c)+' = '+num(dd);
    $('r-p2').textContent=pot+' = ('+num(dd)+' − '+par(c)+') / '+par(a)+' = '+num(d.q);
    if(d.tipo==='unica'){
      res='x = '+num(d.x);nota=T('nota_unica');
      $('r-p3').textContent=ex+' = '+lg+'('+num(d.q)+')'+(es?'':' = ln('+num(d.q)+') / ln('+b+')')+' = '+num(d.u);
      $('r-p4').textContent=k===1?res:'x = '+num(d.u)+' / '+par(k)+' = '+num(d.x);
    }else{
      res=T('res_sin_solucion');nota=T('nota_sin_solucion',{v:num(d.q)});
      $('r-p3').textContent=pot+' > 0';$('r-p4').textContent=res;
    }
    $('r-v').textContent=res;$('r-nota').textContent=nota;
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=res+'. '+nota;},700);
  }
  $('c-base').addEventListener('change',function(){ajustar();pintar();});
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);ajustar();pintar();
})();
