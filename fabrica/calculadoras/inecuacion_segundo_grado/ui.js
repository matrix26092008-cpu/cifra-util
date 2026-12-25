(function(){
  var ids=['a','b','c'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['signo']);ids.forEach(sincronizar);
  var SIG={lt:'<',le:'≤',gt:'>',ge:'≥'};
  function nf(x){return _formato({maximumFractionDigits:4,useGrouping:false}).format(Math.abs(x)<5e-5?0:x).replace('-','−');}
  function signo(){var r=document.querySelector('input[name="signo"]:checked');return r?r.value:'le';}
  function mas(x){return x<0?' − ':' + ';}
  function inecuacion(a,b,c,s){
    var t='';
    if(a!==0)t=(a===1?'':(a===-1?'−':nf(a)))+'x²';
    if(b!==0)t+=(t?mas(b):(b<0?'−':''))+(Math.abs(b)===1?'':nf(Math.abs(b)))+'x';
    if(c!==0)t+=mas(c)+nf(Math.abs(c));
    return t+' '+SIG[s]+' 0';
  }
  /* Notación de intervalos según el país: (a; b], ]a ; b] en francés; llaves para un punto aislado */
  function intervalo(i){
    var sep=CFG.sep||'; ',fr=CFG.intervalos==='fr',inf=(CFG.masinf!==undefined?CFG.masinf:'+∞');
    if(i[0]!==null&&i[0]===i[1])return '{'+nf(i[0])+'}';
    var izq=i[2]?'[':(fr?']':'('),der=i[3]?']':(fr?'[':')');
    return izq+(i[0]===null?'−∞':nf(i[0]))+sep+(i[1]===null?inf:nf(i[1]))+der;
  }
  function notacion(d){
    if(d.forma==='vacio')return '∅';
    if(d.forma==='reales')return 'ℝ';
    return d.intervalos.map(intervalo).join(' ∪ ');
  }
  function condicion(i){
    if(i[0]!==null&&i[0]===i[1])return 'x = '+nf(i[0]);
    if(i[0]===null)return 'x '+(i[3]?'≤':'<')+' '+nf(i[1]);
    if(i[1]===null)return 'x '+(i[2]?'≥':'>')+' '+nf(i[0]);
    return nf(i[0])+' '+(i[2]?'≤':'<')+' x '+(i[3]?'≤':'<')+' '+nf(i[1]);
  }
  function enPalabras(d){
    if(d.forma==='vacio')return T('ninguna');
    if(d.forma==='reales')return T('todos');
    if(d.forma==='menos_punto')return 'x ≠ '+nf(d.x1);
    return d.intervalos.map(condicion).join(' '+T('o')+' ');
  }
  function conjunto(d){
    if(d.forma==='vacio')return '∅';
    if(d.forma==='reales')return '{x : x ∈ ℝ}';
    if(d.forma==='menos_punto')return '{x : x ≠ '+nf(d.x1)+'}';
    return d.intervalos.map(function(i){return '{x : '+condicion(i)+'}';}).join(' ∪ ');
  }
  function recta(d){
    var W=640,H=86,ml=22,mr=22,y=40,pts=[];
    if(d.x1!==null)pts.push(d.x1);
    if(d.x2!==null&&d.x2!==d.x1)pts.push(d.x2);
    var lo=pts.length?pts[0]:-1,hi=pts.length?pts[pts.length-1]:1;
    var pad=(hi-lo)>0?(hi-lo)*0.6:Math.max(2,Math.abs(lo)*0.5);
    var x0=lo-pad,x1=hi+pad;
    function X(x){return ml+(W-ml-mr)*(x-x0)/(x1-x0);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{s:notacion(d)}))+'">';
    s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'"/>';
    function flecha(x,sentido){s+='<polygon class="cx-a" points="'+(x+sentido*12)+','+y+' '+x+','+(y-8)+' '+x+','+(y+8)+'"/>';}
    d.intervalos.forEach(function(i){
      if(i[0]!==null&&i[0]===i[1])return;
      var a=i[0]===null?ml:X(i[0]),b=i[1]===null?W-mr:X(i[1]);
      s+='<line x1="'+a.toFixed(1)+'" x2="'+b.toFixed(1)+'" y1="'+y+'" y2="'+y+'" style="stroke:var(--cx-acento);stroke-width:7"/>';
      if(i[0]===null)flecha(ml,-1);
      if(i[1]===null)flecha(W-mr,1);
    });
    var dentro=d.forma==='punto'||d.intervalos.some(function(i){return i[2]||i[3];});
    pts.forEach(function(p,k){
      var lleno=(d.forma==='reales')||dentro;
      s+='<circle cx="'+X(p).toFixed(1)+'" cy="'+y+'" r="7" style="stroke:var(--cx-acento);stroke-width:3;fill:'+(lleno?'var(--cx-acento)':'var(--cx-fondo)')+'"/>';
      var cerca=k===1&&X(p)-X(pts[0])<70;
      s+='<text class="cx-txt-f" x="'+X(p).toFixed(1)+'" y="'+(cerca?y-16:y+28)+'" text-anchor="middle">'+escapar(nf(p))+'</text>';
    });
    $('g-recta').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.signo=signo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,sol=notacion(d);
    $('r-principal').textContent=CFG.conjunto?conjunto(d):sol;
    $('r-nota').textContent=CFG.conjunto?T('nota_intervalos',{s:sol}):'';
    $('r-ineq').textContent=inecuacion(a,b,c,e.signo);
    var raices,etq='res_raices';
    if(d.grado===1){etq='res_raiz';raices='x = '+nf(d.x1);}
    else if(d.x1===null)raices=T('sin_raices');
    else if(d.x1===d.x2)raices=T('raiz_doble',{x:nf(d.x1)});
    else raices='x₁ = '+nf(d.x1)+CFG.sep+'x₂ = '+nf(d.x2);
    $('e-raices').textContent=T(etq);$('r-raices').textContent=raices;
    $('r-disc').textContent=d.discriminante===null?T('no_hay_disc'):nf(d.discriminante);
    if(!CFG.conjunto)$('r-nota').textContent=enPalabras(d);
    else $('r-nota').textContent=enPalabras(d)+' · '+T('nota_intervalos',{s:sol});
    recta(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:enPalabras(d)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="signo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['signo']);pintar();
})();
