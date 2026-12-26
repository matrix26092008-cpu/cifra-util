(function(){
  var esp=T('espacio')==='1';
  var ids=esp?['x1','y1','z1','x2','y2','z2']:['x1','y1','x2','y2'],voz=null;
  if(!esp)Array.prototype.forEach.call(document.querySelectorAll('[data-z]'),function(n){n.classList.add('cx-oculto');});
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function n6(x){return _formato({maximumFractionDigits:6}).format(Math.abs(x)<5e-7?0:x);}
  function punto(a){return '('+a.map(n6).join(T('sep'))+')';}
  function grafico(x1,y1,x2,y2){
    var W=320,H=300,p=34,cx=(x1+x2)/2,cy=(y1+y2)/2,R=0.7*Math.max(Math.abs(x2-x1),Math.abs(y2-y1))||1;
    var k=(Math.min(W,H)-2*p)/(2*R);
    function X(v){return W/2+(v-cx)*k;}
    function Y(v){return H/2-(v-cy)*k;}
    function f(v){return v.toFixed(1);}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(Math.abs(Y(0)-H/2)<H/2-12)s+='<line class="cx-eje" x1="8" x2="'+(W-20)+'" y1="'+f(Y(0))+'" y2="'+f(Y(0))+'"/><text class="cx-txt" x="'+(W-14)+'" y="'+f(Y(0)+4)+'">x</text>';
    if(Math.abs(X(0)-W/2)<W/2-12)s+='<line class="cx-eje" y1="18" y2="'+(H-8)+'" x1="'+f(X(0))+'" x2="'+f(X(0))+'"/><text class="cx-txt" x="'+f(X(0)-3)+'" y="12">y</text>';
    s+='<path fill="none" stroke="var(--cx-suave)" stroke-dasharray="4 4" d="M'+f(X(x1))+' '+f(Y(y1))+' L'+f(X(x2))+' '+f(Y(y1))+' L'+f(X(x2))+' '+f(Y(y2))+'"/>';
    s+='<line x1="'+f(X(x1))+'" y1="'+f(Y(y1))+'" x2="'+f(X(x2))+'" y2="'+f(Y(y2))+'" style="stroke:var(--cx-acento);stroke-width:2.5"/>';
    [[x1,y1,'P1'],[x2,y2,'P2']].forEach(function(q){
      s+='<circle cx="'+f(X(q[0]))+'" cy="'+f(Y(q[1]))+'" r="4.5" style="fill:var(--cx-tinta)"/><text class="cx-txt-f" x="'+f(X(q[0])+7)+'" y="'+f(Y(q[1])-7)+'">'+q[2]+'</text>';
    });
    s+='<circle cx="'+f(X(cx))+'" cy="'+f(Y(cy))+'" r="4.5" style="fill:var(--cx-fondo,#fff);stroke:var(--cx-acento);stroke-width:2.5"/><text class="cx-txt-f" x="'+f(X(cx)+7)+'" y="'+f(Y(cy)+16)+'">M</text>';
    $('g-seg').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var m=esp?[d.mx,d.my,d.mz]:[d.mx,d.my];
    var dif=esp?[d.dx,d.dy,d.dz]:[d.dx,d.dy];
    $('r-principal').textContent=n6(d.distancia);
    $('r-nota').textContent='d = √('+dif.map(function(v){return v<0?'('+n6(v)+')²':n6(v)+'²';}).join(' + ')+') = '+n6(d.distancia);
    $('r-medio').textContent=punto(m);
    $('r-dx').textContent=n6(d.dx);$('r-dy').textContent=n6(d.dy);$('r-dz').textContent=n6(d.dz);
    grafico(+e.x1,+e.y1,+e.x2,+e.y2);
    $('r-proy').classList.toggle('cx-oculto',!(esp&&(+e.z1||+e.z2)));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{d:n6(d.distancia),m:punto(m)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
