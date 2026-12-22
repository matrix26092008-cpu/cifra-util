(function(){
  var ids=['x1','y1','x2','y2'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function n6(x){return _formato({maximumFractionDigits:6}).format(Math.abs(x)<5e-7?0:x);}
  function ecuacion(m,n){
    var M=n6(m),N=n6(n),s='';
    if(M!==n6(0)){s=(M===n6(1)?'':M===n6(-1)?'−':M)+'x';if(N!==n6(0))s+=(n<0?' − ':' + ')+n6(Math.abs(n));}
    else s=N;
    return 'y = '+s;
  }
  function grafico(x1,y1,x2,y2,m,n){
    var W=320,H=260,p=28;
    var xs=[0,x1,x2],ys=[0,y1,y2];
    var R=1.25*Math.max(1,Math.max.apply(null,xs.concat(ys).map(Math.abs)));
    function X(v){return p+(v+R)/(2*R)*(W-2*p);}
    function Y(v){return H-p-(v+R)/(2*R)*(H-2*p);}
    function f(v){return v.toFixed(1);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(ecuacion(m,n))+'"><defs><clipPath id="rc"><rect x="'+p+'" y="'+p+'" width="'+(W-2*p)+'" height="'+(H-2*p)+'"/></clipPath></defs>';
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+f(Y(0))+'" y2="'+f(Y(0))+'"/><line class="cx-eje" y1="'+p+'" y2="'+(H-p)+'" x1="'+f(X(0))+'" x2="'+f(X(0))+'"/>';
    h+='<text class="cx-txt" x="'+(W-p+6)+'" y="'+f(Y(0)+4)+'">x</text><text class="cx-txt" x="'+f(X(0)-3)+'" y="'+(p-8)+'">y</text>';
    h+='<line clip-path="url(#rc)" x1="'+f(X(-R))+'" y1="'+f(Y(m*-R+n))+'" x2="'+f(X(R))+'" y2="'+f(Y(m*R+n))+'" style="stroke:var(--cx-acento);stroke-width:2.5"/>';
    [[x1,y1,'P1'],[x2,y2,'P2']].forEach(function(q){
      h+='<circle cx="'+f(X(q[0]))+'" cy="'+f(Y(q[1]))+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(X(q[0])+7)+'" y="'+f(Y(q[1])+14)+'">'+q[2]+'</text>';
    });
    $('g-recta').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var ec=ecuacion(d.pendiente,d.ordenada);
    $('r-principal').textContent=ec;
    function neg(v){return v<0?'('+n6(v)+')':n6(v);}
    $('r-nota').textContent='m = ('+n6(+e.y2)+' − '+neg(+e.y1)+') / ('+n6(+e.x2)+' − '+neg(+e.x1)+') = '+n6(d.pendiente);
    $('r-m').textContent=n6(d.pendiente);
    $('r-n').textContent=n6(d.ordenada);
    $('r-cx').textContent=d.corte_x===null?T(d.ordenada===0?'corte_todo':'corte_no'):n6(d.corte_x);
    grafico(+e.x1,+e.y1,+e.x2,+e.y2,d.pendiente,d.ordenada);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=ec;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
