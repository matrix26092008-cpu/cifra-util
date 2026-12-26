(function(){
  var ids=['a','b','c','d'],voz=null;
  var SIG={lt:'<',le:'≤',gt:'>',ge:'≥'};
  function nf(x){return _formato({maximumFractionDigits:4,useGrouping:false}).format(Math.abs(x)<5e-5?0:x).replace('-','−');}
  function signo(){var r=document.querySelector('input[name="signo"]:checked');return r?r.value:'lt';}
  function mas(x){return x<0?' − ':' + ';}
  function lineal(a,b){
    var t='';
    if(a!==0)t=(a===1?'':(a===-1?'−':nf(a)))+'x';
    if(b!==0||!t)t+=t?mas(b)+nf(Math.abs(b)):nf(b);
    return t;
  }
  /* Un valor negativo que entra por el enlace o por defecto */
  function ponerSigno(){var r=CFG.signo&&document.querySelector('input[name="signo"][value="'+CFG.signo+'"]');if(r)r.checked=true;}
  /* Notación de intervalos según el país: (a; b], ]a ; b] en francés; llaves para un punto aislado */
  function intervalo(i){
    var sep=CFG.sep||'; ',fr=CFG.intervalos==='fr',inf=(CFG.masinf!==undefined?CFG.masinf:'+∞');
    if(i[0]!==null&&i[0]===i[1])return '{'+nf(i[0])+'}';
    var izq=i[2]?'[':(fr?']':'('),der=i[3]?']':(fr?'[':')');
    return izq+(i[0]===null?'−∞':nf(i[0]))+sep+(i[1]===null?inf:nf(i[1]))+der;
  }
  function condicion(i){
    if(i[0]!==null&&i[0]===i[1])return 'x = '+nf(i[0]);
    if(i[0]===null)return 'x '+(i[3]?'≤':'<')+' '+nf(i[1]);
    if(i[1]===null)return 'x '+(i[2]?'≥':'>')+' '+nf(i[0]);
    return nf(i[0])+' '+(i[2]?'≤':'<')+' x '+(i[3]?'≤':'<')+' '+nf(i[1]);
  }
  function recta(d){
    var W=640,H=86,ml=22,mr=22,y=40,pts=[];
    if(d.x1!==null)pts.push(d.x1);
    
    var lo=pts.length?pts[0]:-1,hi=pts.length?pts[pts.length-1]:1;
    var pad=(hi-lo)>0?(hi-lo)*0.6:Math.max(2,Math.abs(lo)*0.5);
    var x0=lo-pad,x1=hi+pad;
    function X(x){return ml+(W-ml-mr)*(x-x0)/(x1-x0);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{s:notacion(d)}))+'">';
    s+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'" style="stroke:var(--cx-suave);stroke-width:2"/>';
    function flecha(x,sentido){s+='<polygon class="cx-a" points="'+(x+sentido*12)+','+y+' '+x+','+(y-8)+' '+x+','+(y+8)+'"/>';}
    d.intervalos.forEach(function(i){
      if(i[0]!==null&&i[0]===i[1])return;
      var a=i[0]===null?ml:X(i[0]),b=i[1]===null?W-mr:X(i[1]);
      s+='<line x1="'+a.toFixed(1)+'" x2="'+b.toFixed(1)+'" y1="'+y+'" y2="'+y+'" style="stroke:var(--cx-acento);stroke-width:7"/>';
      if(i[0]===null)flecha(ml,-1);
      if(i[1]===null)flecha(W-mr,1);
    });
    var dentro=d.intervalos.some(function(i){return i[2]||i[3];});
    pts.forEach(function(p,k){
      var lleno=(d.forma==='reales')||dentro;
      s+='<circle cx="'+X(p).toFixed(1)+'" cy="'+y+'" r="7" style="stroke:var(--cx-acento);stroke-width:3;fill:'+(lleno?'var(--cx-acento)':'var(--cx-fondo)')+'"/>';
      var cerca=k===1&&X(p)-X(pts[0])<70;
      s+='<text class="cx-txt-f" x="'+X(p).toFixed(1)+'" y="'+(cerca?y-16:y+28)+'" text-anchor="middle">'+escapar(nf(p))+'</text>';
    });
    $('g-recta').innerHTML=s+'</svg>';
  }
  function notacion(d){
    if(d.forma==='vacio')return '∅';
    if(d.forma==='reales')return 'ℝ';
    return d.intervalos.map(intervalo).join(' ∪ ');
  }
  function enPalabras(d){
    if(d.forma==='vacio')return T('ninguna');
    if(d.forma==='reales')return T('todos');
    return condicion(d.intervalos[0]);
  }
  function conjunto(d){
    if(d.forma==='vacio')return '∅';
    if(d.forma==='reales')return '{x : x ∈ ℝ}';
    return '{x : '+condicion(d.intervalos[0])+'}';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.signo=signo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.a,b=+e.b,c=+e.c,k=+e.d,sol=notacion(d);
    $('r-principal').textContent=CFG.conjunto?conjunto(d):sol;
    $('r-nota').textContent=CFG.conjunto?enPalabras(d)+' · '+T('nota_intervalos',{s:sol}):enPalabras(d);
    $('r-ineq').textContent=lineal(a,b)+' '+SIG[e.signo]+' '+lineal(c,k);
    $('r-agrupa').textContent=(d.coef===0?'0':lineal(d.coef,0))+' '+SIG[e.signo]+' '+nf(d.termino);
    $('r-paso').textContent=d.coef===0?T('sin_x'):T(d.invierte?'cambia':'no_cambia',{a:nf(d.coef)});
    recta(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:enPalabras(d)});},700);
  }
  ponerSigno();ids.forEach(iniciarCampo);parametrosUrl(ids,['signo']);ids.forEach(sincronizar);
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="signo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['signo']);pintar();
})();
