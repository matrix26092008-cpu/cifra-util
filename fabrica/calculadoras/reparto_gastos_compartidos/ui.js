(function(){
  var N=8,pids=[],k,ids,voz=null;
  for(k=1;k<=N;k++)pids.push('pago'+k);
  ids=['personas'].concat(pids);
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function entrada(){
    var v=leerCampos('c-',ids),n=Number(v.personas),pagos=[],i;
    if(v.personas===''||!(n>=2&&n<=8&&n===Math.floor(n)))return {personas:v.personas===''?NaN:n,pagos:[]};
    for(i=1;i<=n;i++)pagos.push(v['pago'+i]===''?0:Number(v['pago'+i]));
    return {personas:n,pagos:pagos};
  }
  function filas(n){Array.prototype.forEach.call(document.querySelectorAll('[data-fila]'),function(el){el.classList.toggle('cx-oculto',+el.getAttribute('data-fila')>n);});}
  function barras(d){
    var W=640,fila=34,H=d.personas.length*fila+10,mc=W/2+30,mx=0,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',half=(W-130)/2;
    d.personas.forEach(function(p){mx=Math.max(mx,Math.abs(p.saldo));});
    if(!(mx>0))mx=1;
    s+='<line class="cx-eje" x1="'+mc+'" x2="'+mc+'" y1="2" y2="'+(H-2)+'"/>';
    d.personas.forEach(function(p,i){
      var y=i*fila+6,w=Math.abs(p.saldo)/mx*half,pos=p.saldo>=0;
      s+='<text class="cx-txt-f" x="12" y="'+(y+16)+'">'+escapar(T('persona'))+' '+p.persona+'</text>';
      if(w>=0.5)s+='<rect class="'+(pos?'cx-a':'cx-b')+'" x="'+(pos?mc:mc-w).toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="22" rx="3"/>';
      s+='<text class="cx-txt-f" x="'+(pos?mc+w+6:mc-w-6).toFixed(1)+'" y="'+(y+16)+'" text-anchor="'+(pos?'start':'end')+'">'+(p.saldo>0.005?'+':'')+dinero(Math.abs(p.saldo)<0.005?0:p.saldo,2)+'</text>';
    });
    $('g-saldos').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=entrada();filas(e.personas>=2&&e.personas<=8?e.personas:0);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-cuota').textContent=dinero(d.cuota,2);
    $('r-nota').textContent=T('nota_cifra');
    $('r-total').textContent=dinero(d.total,2);
    $('r-ntrans').textContent=fmt(d.n_transferencias,0);
    barras(d);
    $('r-pagos').innerHTML=d.transferencias.length?d.transferencias.map(function(t){return '<li><span>'+escapar(T('paga_a',{de:t.de,a:t.a}))+'</span><b>'+dinero(t.importe,2)+'</b></li>';}).join(''):'<li><span>'+escapar(T('nadie'))+'</span></li>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.cuota,2),t:dinero(d.total,2),n:fmt(d.n_transferencias,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
