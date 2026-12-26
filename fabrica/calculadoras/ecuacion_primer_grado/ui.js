(function(){
  var ids=['a','b','c','d'],voz=null;
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  function neg(s){return s.replace('-','−');}
  function num(v){return neg(n(v));}
  function term(k){return k===1?'x':(k===-1?'−x':num(k)+'x');}
  function mas(v){return (v<0?' − ':' + ')+n(Math.abs(v));}
  function miembro(p,q){if(p===0)return num(q);return term(p)+(q===0?'':mas(q));}
  function grafico(e,d){
    var a=+e.a,b=+e.b,c=+e.c,dd=+e.d,x0=d.x===null?0:d.x,anc=Math.max(5,Math.abs(x0)*0.5),W=640,H=260,m=14,mb=34;
    var xs=[x0-anc,x0+anc],ys=[a*xs[0]+b,a*xs[1]+b,c*xs[0]+dd,c*xs[1]+dd];
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);if(!(hi-lo>0)){lo-=1;hi+=1;}
    var X=function(x){return m+(W-2*m)*(x-xs[0])/(2*anc);},Y=function(y){return m+(H-m-mb)*(hi-y)/(hi-lo);};
    function recta(p,q,estilo){return '<line x1="'+X(xs[0]).toFixed(1)+'" y1="'+Y(p*xs[0]+q).toFixed(1)+'" x2="'+X(xs[1]).toFixed(1)+'" y2="'+Y(p*xs[1]+q).toFixed(1)+'" style="'+estilo+'"/>';}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(lo<0&&hi>0)s+='<line class="cx-eje" x1="'+m+'" x2="'+(W-m)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    s+=recta(a,b,'stroke:var(--cx-acento);stroke-width:3')+recta(c,dd,'stroke:var(--cx-suave);stroke-width:2.5;stroke-dasharray:8 6');
    if(d.x!==null)s+='<circle cx="'+X(d.x).toFixed(1)+'" cy="'+Y(d.miembro).toFixed(1)+'" r="6" style="fill:var(--cx-acento)"/>';
    [xs[0],x0,xs[1]].forEach(function(v,i){s+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-8)+'" text-anchor="'+['start','middle','end'][i]+'">x = '+escapar(num(v))+'</text>';});
    $('g-fig').innerHTML=s+'</svg><p class="cx-ayuda">'+escapar(T('leyenda'))+'</p>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);$('r-voz').textContent='';clearTimeout(voz);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,dd=+e.d,res,nota;
    var p1=miembro(a,b)+' = '+miembro(c,dd);
    var p2=(d.coef===0?'0·x':term(d.coef))+' = '+num(d.termino);
    if(d.tipo==='unica'){res='x = '+num(d.x);nota=T('nota_unica',{v:num(d.miembro)});}
    else{res=T('res_'+d.tipo);nota=T('nota_'+d.tipo,{v:num(d.termino)});}
    $('r-v').textContent=res;$('r-nota').textContent=nota;
    $('r-p1').textContent=p1;$('r-p2').textContent=p2;
    $('r-p3').textContent=d.tipo==='unica'?'x = '+num(d.termino)+' / '+(d.coef<0?'('+num(d.coef)+')':num(d.coef)):'0 = '+num(d.termino);
    $('r-p4').textContent=res;
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=res+'. '+nota;},700);
  }
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);pintar();
})();
