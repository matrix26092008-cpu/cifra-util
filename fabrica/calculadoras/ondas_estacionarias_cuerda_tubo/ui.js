(function(){
  var nums=['largo','v','n'],sels=['tipo'],voz=null;
  function num(x){return _formato({maximumSignificantDigits:5}).format(x);}
  nums.forEach(iniciarCampo);
  parametrosUrl(nums.concat(sels));
  nums.forEach(sincronizar);
  /* Amplitud de desplazamiento a lo largo de la cuerda o del tubo (dibujada en vertical). El tubo cerrado tiene la pared a la izquierda. */
  function grafico(e){
    var W=320,H=130,x0=12,x1=308,cy=60,A=34,t=e.tipo,n=Number(e.n);
    function y(u){return t==='s'?Math.sin(n*Math.PI*u):t==='a'?Math.cos(n*Math.PI*u):Math.sin(n*Math.PI*u/2);}
    function curva(s){var p='';for(var k=0;k<=400;k++){var u=k/400;p+=(k?'L':'M')+(x0+u*(x1-x0)).toFixed(1)+' '+(cy-s*A*y(u)).toFixed(1);}return p;}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    if(t==='s'){h+='<path d="M'+x0+' '+(cy-16)+'V'+(cy+16)+'M'+x1+' '+(cy-16)+'V'+(cy+16)+'" stroke="var(--cx-suave)" stroke-width="4" fill="none"/>';}
    else{h+='<path d="M'+x0+' '+(cy-A-8)+'H'+x1+'M'+x0+' '+(cy+A+8)+'H'+x1+(t==='c'?'M'+x0+' '+(cy-A-8)+'V'+(cy+A+8):'')+'" stroke="var(--cx-suave)" stroke-width="2.5" fill="none"/>';}
    h+='<path class="cx-la" d="'+curva(1)+'"/><path class="cx-lb" d="'+curva(-1)+'"/>';
    var total=t==='c'?(n+1)/2:t==='a'?n:n+1;
    for(var k=0;k<total;k++){var u=t==='s'?k/n:t==='a'?(2*k+1)/(2*n):2*k/n;h+='<circle class="cx-c" cx="'+(x0+u*(x1-x0)).toFixed(1)+'" cy="'+cy+'" r="3.5"/>';}
    h+='<text class="cx-txt" x="'+((x0+x1)/2)+'" y="'+(H-6)+'" text-anchor="middle">L = '+escapar(num(Number(e.largo)))+' m</text>';
    $('g-on').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',nums.concat(sels));
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.f)+' Hz';
    $('r-nota').textContent=T('nota',{n:Number(e.n)});
    $('r-f1').textContent=num(d.f1)+' Hz';
    $('r-lam').textContent=num(d.lam)+' m';
    $('r-nodos').textContent=num(d.nodos);
    $('r-vientres').textContent=num(d.vientres);
    var h='';for(var k=1;k<=5;k++){var a=e.tipo==='c'?2*k-1:k;h+='<li><span>'+escapar(T('fila',{n:a}))+'</span><b>'+escapar(num(a*d.f1))+' Hz</b></li>';}
    $('r-serie').innerHTML=h;
    $('r-formula').textContent=T('formula_'+e.tipo);
    grafico(e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.f)+' Hz';},700);
  }
  nums.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',sels,pintar);
  iniciarCopiar(nums.concat(sels));pintar();
})();
