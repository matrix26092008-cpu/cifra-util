(function(){
  var ids=['x','b'],voz=null;
  parametrosUrl(ids,['base']);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function base(){var r=document.querySelector('input[name="base"]:checked');return r?r.value:'10';}
  function n8(v){return _formato({maximumSignificantDigits:8}).format(Math.abs(v)<1e-12?0:v);}
  function etqBase(v,b){return v==='e'?'e':n8(b);}
  function grafico(x,b,y){
    var W=320,H=220,p=30,xm=Math.max(2,2*x),N=160,pts=[],i,v;
    function lg(t){return Math.log(t)/Math.log(b);}
    for(i=1;i<=N;i++){v=xm*i/N;pts.push([v,lg(v)]);}
    var lo=Math.min(0,y),hi=Math.max(0,y);
    pts.forEach(function(q){if(q[0]>=xm/40){lo=Math.min(lo,q[1]);hi=Math.max(hi,q[1]);}});
    if(hi-lo<1e-9)hi=lo+1;
    function X(t){return p+t/xm*(W-2*p);}
    function Y(t){return H-p-(t-lo)/(hi-lo)*(H-2*p);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><defs><clipPath id="lc"><rect x="'+p+'" y="'+p+'" width="'+(W-2*p)+'" height="'+(H-2*p)+'"/></clipPath></defs>';
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/><line class="cx-eje" x1="'+p+'" x2="'+p+'" y1="'+p+'" y2="'+(H-p)+'"/>';
    h+='<polyline clip-path="url(#lc)" fill="none" style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(q){return X(q[0]).toFixed(1)+','+Y(q[1]).toFixed(1);}).join(' ')+'"/>';
    h+='<circle cx="'+X(x).toFixed(1)+'" cy="'+Y(y).toFixed(1)+'" r="4.5" style="fill:var(--cx-tinta)"/>';
    h+='<text class="cx-txt" x="'+(W-p)+'" y="'+(H-8)+'" text-anchor="end">x = '+escapar(corto(xm))+'</text><text class="cx-txt" x="'+p+'" y="'+(p-10)+'">y</text>';
    $('g-log').innerHTML=h+'</svg>';
  }
  function pintar(){
    var m=base();
    $('bl-b').classList.toggle('cx-oculto',m!=='otra');
    var e=leerCampos('c-',ids);e.base=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var B=etqBase(m,d.base_usada),X=n8(+e.x),Y=n8(d.resultado);
    $('r-principal').textContent=Y;
    $('r-nota').textContent=T('nota',{b:B,x:X,y:Y});
    $('r-ln').textContent=n8(d.ln);$('r-l10').textContent=n8(d.log10);$('r-l2').textContent=n8(d.log2);
    grafico(+e.x,d.base_usada,d.resultado);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota',{b:B,x:X,y:Y});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="base"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['base']);pintar();
})();
