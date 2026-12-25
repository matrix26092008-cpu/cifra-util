(function(){
  var ids=['a1','a2','a3','b1','b2','b3'],voz=null;
  parametrosUrl(ids,['dim']);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function dim(){var r=document.querySelector('input[name="dim"]:checked');return r?r.value:'2';}
  function num(x){return _formato({maximumFractionDigits:4}).format(Math.abs(x)<5e-5?0:x);}
  /* Componentes separadas por «;» para no confundirlas con la coma decimal. */
  function vec(v){return '('+v.map(num).join('; ')+')';}
  function grafico(a,b){
    var W=320,H=280,p=20,s=[a[0]+b[0],a[1]+b[1]];
    var R=1.15*Math.max(1,Math.abs(a[0]),Math.abs(a[1]),Math.abs(b[0]),Math.abs(b[1]),Math.abs(s[0]),Math.abs(s[1]));
    var u=(H-2*p)/(2*R);
    function X(v){return W/2+v*u;}
    function Y(v){return H/2-v*u;}
    function f(v){return v.toFixed(1);}
    function flecha(v,nombre,color){
      var x=X(v[0]),y=Y(v[1]),g=Math.atan2(y-H/2,x-W/2),o='';
      if(v[0]===0&&v[1]===0)return '';
      o+='<line x1="'+W/2+'" y1="'+H/2+'" x2="'+f(x)+'" y2="'+f(y)+'" style="stroke:'+color+';stroke-width:2.5"/>';
      o+='<path d="M'+f(x)+' '+f(y)+'L'+f(x-9*Math.cos(g-0.4))+' '+f(y-9*Math.sin(g-0.4))+'L'+f(x-9*Math.cos(g+0.4))+' '+f(y-9*Math.sin(g+0.4))+'Z" style="fill:'+color+'"/>';
      return o+'<text class="cx-txt-f" x="'+f(x+6)+'" y="'+f(y-6)+'">'+nombre+'</text>';
    }
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+H/2+'" y2="'+H/2+'"/><line class="cx-eje" x1="'+W/2+'" x2="'+W/2+'" y1="'+p+'" y2="'+(H-p)+'"/>';
    h+='<polyline fill="none" stroke-dasharray="4 4" points="'+f(X(a[0]))+','+f(Y(a[1]))+' '+f(X(s[0]))+','+f(Y(s[1]))+' '+f(X(b[0]))+','+f(Y(b[1]))+'" style="stroke:var(--cx-tinta);stroke-width:1"/>';
    h+=flecha(a,'a','var(--cx-tinta)')+flecha(b,'b','var(--cx-tinta)')+flecha(s,'a+b','var(--cx-acento)');
    $('g-vec').innerHTML=h+'</svg>';
  }
  function pintar(){
    var n=dim();
    $('f-a3').classList.toggle('cx-oculto',n!=='3');$('f-b3').classList.toggle('cx-oculto',n!=='3');
    var e=leerCampos('c-',ids);e.dim=n;var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=[+e.a1,+e.a2],b=[+e.b1,+e.b2],s=[d.s1,d.s2];
    if(n==='3'){a.push(+e.a3);b.push(+e.b3);s.push(d.s3);}
    $('r-principal').textContent=num(d.escalar);
    $('r-nota').textContent='a = '+vec(a)+' · b = '+vec(b);
    $('r-s').textContent=vec(s);
    $('r-ma').textContent=num(d.modulo_a);$('r-mb').textContent=num(d.modulo_b);$('r-ms').textContent=num(d.modulo_suma);
    $('r-ang').textContent=d.angulo===null?T('angulo_nd'):num(d.angulo)+'°';
    $('r-rad').textContent=d.angulo===null?T('angulo_nd'):num(d.angulo*Math.PI/180)+' rad';
    $('caja-graf').classList.toggle('cx-oculto',n==='3');
    if(n==='2')grafico(a,b);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=num(d.escalar);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="dim"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['dim']);pintar();
})();
