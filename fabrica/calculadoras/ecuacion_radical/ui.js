(function(){
  var ids=['a','b','c','d'],voz=null;
  function nf(x){return _formato({maximumFractionDigits:4,useGrouping:false}).format(Math.abs(x)<5e-5?0:x).replace('-','−');}
  function lineal(a,b){
    var t='';
    if(a!==0)t=(a===1?'':(a===-1?'−':nf(a)))+'x';
    if(b!==0||!t)t+=t?(b<0?' − ':' + ')+nf(Math.abs(b)):nf(b);
    return t;
  }
  function cuadratica(A,B,C){
    var t='';
    [[A,'x²'],[B,'x'],[C,'']].forEach(function(q){
      var k=q[0];if(k===0)return;
      var v=Math.abs(k),num=(v===1&&q[1])?'':nf(v);
      t+=t?(k<0?' − ':' + ')+num+q[1]:(k<0?'−':'')+num+q[1];
    });
    return (t||'0')+' = 0';
  }
  function grafica(a,b,c,d,r){
    var W=640,H=260,ml=16,mr=16,mt=14,mb=22;
    var xs=r.candidatas.map(function(p){return p.x;});
    if(a!==0)xs.push(-b/a);
    if(!xs.length)xs=[0];
    var lo=Math.min.apply(null,xs),hi=Math.max.apply(null,xs),amp=hi-lo;
    var pad=amp>0?amp*0.35:Math.max(3,Math.abs(lo)*0.5),x0=lo-pad,x1=hi+pad;
    /* parte del intervalo donde existe la raíz */
    var d0=x0,d1=x1;
    if(a>0)d0=Math.max(x0,-b/a);else if(a<0)d1=Math.min(x1,-b/a);
    var hay=d1>d0&&(a!==0||b>=0),curva=[];
    if(hay)for(var i=0;i<=80;i++){
      var t=i/80,x=a>0?d0+(d1-d0)*t*t:(a<0?d1-(d1-d0)*t*t:d0+(d1-d0)*t);
      curva.push([x,Math.sqrt(Math.max(a*x+b,0))]);
    }
    var ys=[0,c*x0+d,c*x1+d];curva.forEach(function(p){ys.push(p[1],-p[1]);});
    var ymin=Math.min.apply(null,ys),ymax=Math.max.apply(null,ys);
    if(ymax-ymin<1e-9){ymin-=1;ymax+=1;}
    var m=(ymax-ymin)*0.08;ymin-=m;ymax+=m;
    function X(x){return ml+(W-ml-mr)*(x-x0)/(x1-x0);}
    function Y(v){return mt+(H-mt-mb)*(ymax-v)/(ymax-ymin);}
    function camino(s){return curva.map(function(p){return X(p[0]).toFixed(1)+','+Y(s*p[1]).toFixed(1);}).join(' ');}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'" style="stroke:var(--cx-suave);stroke-width:1"/>';
    if(hay){
      s+='<polyline points="'+camino(-1)+'" style="fill:none;stroke:var(--cx-suave);stroke-width:2;stroke-dasharray:6 5"/>';
      s+='<polyline points="'+camino(1)+'" style="fill:none;stroke:var(--cx-acento);stroke-width:3"/>';
    }
    s+='<line x1="'+X(x0).toFixed(1)+'" y1="'+Y(c*x0+d).toFixed(1)+'" x2="'+X(x1).toFixed(1)+'" y2="'+Y(c*x1+d).toFixed(1)+'" style="stroke:var(--cx-suave);stroke-width:2"/>';
    var antes=null;
    r.candidatas.forEach(function(p){
      var px=X(p.x),py=Y(p.derecha),cerca=antes!==null&&Math.abs(px-antes)<60;antes=px;
      s+='<circle cx="'+px.toFixed(1)+'" cy="'+py.toFixed(1)+'" r="6" style="stroke:var(--cx-acento);stroke-width:2.5;fill:'+(p.valida?'var(--cx-acento)':'var(--cx-fondo)')+'"/>';
      var ty=py<40?py+(cerca?34:20):py-(cerca?26:12);
      s+='<text class="cx-txt-f" x="'+px.toFixed(1)+'" y="'+ty.toFixed(1)+'" text-anchor="middle">x = '+escapar(nf(p.x))+'</text>';
    });
    $('g-graf').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);
    var r=detalle(e);
    if(r.error){mostrarError(r.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,d=+e.d,sep=CFG.sep||'; ';
    var validas=r.candidatas.filter(function(p){return p.valida;});
    var falsas=r.candidatas.filter(function(p){return !p.valida;});
    var sol=validas.length?validas.map(function(p){return 'x = '+nf(p.x);}).join(sep):T('sin_solucion');
    $('r-principal').textContent=sol;
    $('r-nota').textContent=T(falsas.length?(falsas.length>1?'nota_falsas':'nota_falsa'):(r.n_candidatas?'nota_todas':'nota_ninguna'));
    $('r-ecu').textContent='√('+lineal(a,b)+') = '+lineal(c,d);
    $('r-cuad').textContent=cuadratica(r.A,r.B,r.C);
    $('r-disc').textContent=r.discriminante===null?T('no_aplica'):nf(r.discriminante);
    $('r-cand').textContent=r.n_candidatas?r.candidatas.map(function(p){return nf(p.x);}).join(sep):T('ninguna');
    $('r-comp').textContent=r.n_candidatas?r.candidatas.map(function(p){
      var izq=p.radicando<0?T('no_real'):'√'+nf(p.radicando)+' = '+nf(Math.sqrt(p.radicando));
      return 'x = '+nf(p.x)+': '+izq+(p.valida?'':' ≠ '+nf(p.derecha))+' ('+T(p.valida?'vale':'no_vale')+')';
    }).join(' · '):T('ninguna');
    $('r-falsas').textContent=falsas.length?falsas.map(function(p){return nf(p.x);}).join(sep):T('ninguna');
    grafica(a,b,c,d,r);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:sol});},700);
  }
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
