(function(){
  var ids=['modo','n','k'],voz=null,MODOS=['permutaciones','variaciones','variaciones_rep','combinaciones','combinaciones_rep'];
  parametrosUrl(['modo'],[]);
  if(MODOS.indexOf($('c-modo').value)<0)$('c-modo').value='combinaciones';
  parametrosUrl(['n','k'],[]);['n','k'].forEach(iniciarCampo);['n','k'].forEach(sincronizar);
  function sci(s){
    var m=Number(s.slice(0,7))/Math.pow(10,Math.min(7,s.length)-1);
    return _formato({maximumFractionDigits:5}).format(m)+' × 10^'+(s.length-1);
  }
  function num(d){return d.cifras>30?sci(d.exacto):_formato({}).format(BigInt(d.exacto));}
  function cuenta(m,n,k){
    var ab='!';
    if(m==='permutaciones')return n+ab;
    if(m==='variaciones')return n+'! / ('+n+' − '+k+')!';
    if(m==='variaciones_rep')return n+'^'+k;
    if(m==='combinaciones')return n+'! / ('+k+'! · ('+n+' − '+k+')!)';
    return '('+n+' + '+k+' − 1)! / ('+k+'! · ('+n+' − 1)!)';
  }
  function tabla(n,k,act){
    var h='<table style="width:100%;border-collapse:collapse"><tbody>';
    MODOS.forEach(function(m){
      var d=detalle({modo:m,n:n,k:k}),v=d.error?'—':(d.cifras>15?sci(d.exacto):num(d)),b=m===act?'font-weight:700':'';
      h+='<tr style="'+b+'"><th scope="row" style="text-align:left;padding:.2rem .4rem;font-weight:inherit">'+escapar(T('m_'+m))+'</th><td class="num" style="text-align:right;padding:.2rem .4rem;overflow-wrap:anywhere">'+v+'</td></tr>';
    });
    $('g-tabla').innerHTML=h+'</tbody></table>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),m=e.modo;
    $('f-k').classList.toggle('cx-oculto',m==='permutaciones');
    $('a-modo').textContent=T('ayuda_'+m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var n=+e.n,k=+e.k;
    $('r-etq').textContent=T('m_'+m);
    $('r-principal').textContent=num(d);
    $('r-nota').textContent=cuenta(m,n,k)+' = '+num(d);
    $('r-cifras').textContent=fmt(d.cifras,0);
    $('r-prob').textContent=d.exacto==='0'?'—':(d.cifras>15?'1 / '+sci(d.exacto):'1 / '+num(d));
    tabla(e.n,e.k,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:T('m_'+m),r:num(d)});},700);
  }
  $('c-modo').addEventListener('change',pintar);
  ['n','k'].forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
