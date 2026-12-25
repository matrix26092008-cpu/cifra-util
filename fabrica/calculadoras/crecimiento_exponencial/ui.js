(function(){
  var ids=['n0','r','t'],voz=null;
  parametrosUrl(ids,['tipo']);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function tipo(){var x=document.querySelector('input[name="tipo"]:checked');return x?x.value:'crece';}
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:5}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function grafico(e,d){
    var W=320,H=220,p=30,n0=+e.n0,t=+e.t,fin=t>0?1.25*t:10,paso=Math.log(d.factor),N=120,i,u,v,pts=[],max=0;
    if(Math.log(n0)+fin*paso>Math.log(1e300))fin=t;
    for(i=0;i<=N;i++){u=fin*i/N;v=n0*Math.exp(u*paso);pts.push([u,v]);max=Math.max(max,v);}
    max=Math.max(max,d.resultado);
    function X(a){return p+a/fin*(W-2*p);}
    function Y(a){return H-p-a/max*(H-2*p);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+(H-p)+'" y2="'+(H-p)+'"/><line class="cx-eje" x1="'+p+'" x2="'+p+'" y1="'+p+'" y2="'+(H-p)+'"/>';
    h+='<polyline fill="none" style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(q){return X(q[0]).toFixed(1)+','+Y(q[1]).toFixed(1);}).join(' ')+'"/>';
    h+='<circle cx="'+X(t).toFixed(1)+'" cy="'+Y(d.resultado).toFixed(1)+'" r="4.5" style="fill:var(--cx-tinta)"/>';
    h+='<text class="cx-txt" x="'+(W-p)+'" y="'+(H-8)+'" text-anchor="end">t = '+escapar(n(Math.round(fin*100)/100))+'</text><text class="cx-txt" x="'+p+'" y="'+(p-10)+'">N = '+escapar(corto(max))+'</text>';
    $('g-exp').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.tipo=tipo();
    $('r-etq-tiempo').textContent=T(e.tipo==='crece'?'res_doble':'res_semivida');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var R=n(d.resultado),v={n0:n(+e.n0),r:n(+e.r),t:n(+e.t),N:R};
    $('r-principal').textContent=R;
    $('r-nota').textContent=T(e.tipo==='crece'?'nota_crece':'nota_decrece',v);
    $('r-cambio').textContent=(d.cambio>0?'+':'')+n(d.cambio);
    $('r-factor').textContent=n(d.factor);$('r-mult').textContent=n(d.multiplicador);
    $('r-tiempo').textContent=d.tiempo===null?T('no_existe'):T('periodos',{v:n(d.tiempo)});
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(e.tipo==='crece'?'nota_crece':'nota_decrece',v);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo']);pintar();
})();
