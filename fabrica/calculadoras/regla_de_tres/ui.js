(function(){
  var ids=['a','b','c'],voz=null,PCT=CFG.pct!==undefined?CFG.pct:' %';
  var EJ={directa:{a:3,b:12,c:5},inversa:{a:4,b:6,c:8}};
  function tipo(){var r=document.querySelector('input[name="tipo"]:checked');return r?r.value:'directa';}
  function nf(x){return _formato({maximumFractionDigits:4}).format(x);}
  ids.forEach(iniciarCampo);parametrosUrl(ids,['tipo']);
  function ajustar(m,poner){
    $('a-tipo').textContent=T('ayuda_'+m);
    $('r-formula').textContent=T('formula_'+m);
    $('e-const').textContent=T('res_const_'+m);
    if(poner){ids.forEach(function(k){$('c-'+k).value=EJ[m][k];});}
    ids.forEach(sincronizar);
  }
  var p;try{p=new URLSearchParams(location.search);}catch(er){p=null;}
  ajustar(tipo(),!(p&&p.has('a')));
  function grafico(d,e,m){
    var a=+e.a,b=+e.b,c=+e.c,x=d.resultado,W=640,H=260,ml=46,mr=18,mt=16,mb=34,i;
    var xmax=Math.max(a,c)*1.3,ymax=Math.max(b,x)*1.3,xmin=m==='inversa'?Math.min(a,c)*0.45:0,pts=[];
    function X(v){return ml+(W-ml-mr)*(v-0)/xmax;}
    function Y(v){return mt+(H-mt-mb)*(ymax-v)/ymax;}
    for(i=0;i<=80;i++){var u=xmin+(xmax-xmin)*i/80,v=m==='directa'?d.constante*u:d.constante/u;if(v<=ymax&&u>0)pts.push(X(u).toFixed(1)+','+Y(v).toFixed(1));else if(m==='directa')break;}
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/><line class="cx-eje" x1="'+ml+'" x2="'+ml+'" y1="'+mt+'" y2="'+Y(0)+'"/>';
    s+='<polyline class="cx-la" points="'+pts.join(' ')+'"/>';
    [[a,b,'cx-b',T('punto_dado')],[c,x,'cx-a',T('punto_pedido')]].forEach(function(q){
      s+='<line class="cx-lb" x1="'+X(q[0]).toFixed(1)+'" x2="'+X(q[0]).toFixed(1)+'" y1="'+Y(q[1]).toFixed(1)+'" y2="'+Y(0)+'"/>';
      s+='<line class="cx-lb" x1="'+ml+'" x2="'+X(q[0]).toFixed(1)+'" y1="'+Y(q[1]).toFixed(1)+'" y2="'+Y(q[1]).toFixed(1)+'"/>';
      s+='<circle class="'+q[2]+'" cx="'+X(q[0]).toFixed(1)+'" cy="'+Y(q[1]).toFixed(1)+'" r="6"/>';
      s+='<text class="cx-txt-f" x="'+X(q[0]).toFixed(1)+'" y="'+(H-14)+'" text-anchor="middle">'+escapar(nf(q[0]))+'</text>';
      s+='<text class="cx-txt-f" x="'+(ml+6)+'" y="'+(Y(q[1])-6).toFixed(1)+'">'+escapar(nf(q[1]))+'</text>';
    });
    $('g-rel').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=tipo(),e=leerCampos('c-',ids);e.tipo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=nf(d.resultado);
    $('r-nota').textContent=T('nota_'+m,{a:nf(+e.a),b:nf(+e.b),c:nf(+e.c),x:nf(d.resultado)});
    $('r-const').textContent=nf(d.constante);
    $('r-razon').textContent=nf(d.razon);
    $('r-cambio').textContent=(d.cambio_pct>0?'+':'')+nf(d.cambio_pct)+PCT;
    grafico(d,e,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{x:nf(d.resultado)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(r){r.addEventListener('change',function(){ajustar(tipo(),true);pintar();});});
  iniciarCopiar(ids,['tipo']);pintar();
})();
