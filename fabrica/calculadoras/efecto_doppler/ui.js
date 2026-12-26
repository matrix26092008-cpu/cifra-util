(function(){
  var nums=['f','v','vf','vo'],sels=['mf','mo'],voz=null;
  function num(x){return _formato({maximumSignificantDigits:5}).format(x);}
  nums.forEach(iniciarCampo);
  parametrosUrl(nums.concat(sels));
  nums.forEach(sincronizar);
  function ajustar(){
    $('f-vf').classList.toggle('cx-oculto',$('c-mf').value==='r');
    $('f-vo').classList.toggle('cx-oculto',$('c-mo').value==='r');
  }
  /* Frentes de onda: fuente a la izquierda, observador a la derecha. Cada círculo se emitió un periodo antes que el anterior. */
  function grafico(e){
    var W=320,H=178,cy=78,v=Number(e.v),sig={a:1,x:-1,r:0};
    var mf=sig[e.mf]*(e.mf==='r'?0:Number(e.vf))/v,n=5,R=13,cx=130;
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'" style="overflow:hidden">';
    for(var i=1;i<=n;i++){h+='<circle cx="'+(cx-mf*R*i).toFixed(1)+'" cy="'+cy+'" r="'+(R*i)+'" fill="none" stroke="var(--cx-suave)" stroke-width="1.3"/>';}
    h+='<circle class="cx-a" cx="'+cx+'" cy="'+cy+'" r="6"/>';
    h+='<circle class="cx-c" cx="262" cy="'+cy+'" r="6"/>';
    function flecha(x,s,cls){if(!s)return '';var x2=x+s*28;return '<path class="'+cls+'" d="M'+x+' '+(cy-14)+'H'+x2+'M'+(x2-s*6)+' '+(cy-19)+'L'+x2+' '+(cy-14)+'L'+(x2-s*6)+' '+(cy-9)+'"/>';}
    h+=flecha(cx,sig[e.mf],'cx-la');
    h+=flecha(262,-sig[e.mo],'cx-la');
    h+='<text class="cx-txt-f" x="'+cx+'" y="'+(cy+R*n+18)+'" text-anchor="middle">'+escapar(T('fuente'))+'</text>';
    h+='<text class="cx-txt-f" x="262" y="'+(cy+R*n+18)+'" text-anchor="middle">'+escapar(T('observador'))+'</text>';
    $('g-do').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',nums.concat(sels));
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.fo)+' Hz';
    $('r-nota').textContent=Math.abs(d.df)<1e-9?T('igual'):(d.df>0?T('agudo'):T('grave'));
    $('r-df').textContent=(d.df>1e-9?'+':'')+num(Math.abs(d.df)<1e-9?0:d.df)+' Hz';
    $('r-razon').textContent=num(d.razon);
    $('r-lam0').textContent=num(d.lam0)+' m';
    $('r-lam').textContent=num(d.lam)+' m';
    grafico(e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.fo)+' Hz';},700);
  }
  ajustar();
  nums.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',sels,function(){ajustar();pintar();});
  iniciarCopiar(nums.concat(sels));pintar();
})();
