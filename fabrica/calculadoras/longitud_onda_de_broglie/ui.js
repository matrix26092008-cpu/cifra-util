(function(){
  var ids=['m','vel','ek'],sels=['part','ue'],conK=CFG.energia===true,voz=null;
  function num(x){var a=Math.abs(x),f=_formato({maximumSignificantDigits:5});
    if(a===0||(a<1e7&&a>=1e-3))return f.format(x);
    var p=x.toExponential(4).split('e');
    return f.format(Number(p[0]))+' × 10'+String(Number(p[1])).replace(/./g,function(c){return c==='-'?'⁻':'⁰¹²³⁴⁵⁶⁷⁸⁹'.charAt(Number(c));});}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return conK&&r?r.value:'v';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(sels),conK?['modo']:[]);
  if(!conK)$('f-modo').classList.add('cx-oculto');
  function ajustar(){
    var k=modo()==='k';
    $('f-m').classList.toggle('cx-oculto',$('c-part').value!=='o');
    $('f-vel').classList.toggle('cx-oculto',k);
    $('f-ek').classList.toggle('cx-oculto',!k);
    $('f-ue').classList.toggle('cx-oculto',!k);
  }
  /* Curva λ = h/(m·v) entre un tercio y el doble de la velocidad actual; sin cifras en los ejes, solo el punto marcado. */
  function grafico(d){
    var W=320,H=170,x0=30,x1=306,y0=16,y1=138,a=1/3,b=2;
    function X(r){return x0+(r-a)/(b-a)*(x1-x0);}
    function Y(r){return y1-(1/r)*a*(y1-y0);}
    var pts=[];for(var i=0;i<=60;i++){var r=a+(b-a)*i/60;pts.push(X(r).toFixed(1)+','+Y(r).toFixed(1));}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<path d="M'+x0+' '+(y0-6)+'V'+y1+'H'+x1+'" fill="none" stroke="var(--cx-suave)" stroke-width="1.2"/>';
    h+='<polyline class="cx-la" points="'+pts.join(' ')+'"/>';
    h+='<circle class="cx-a" cx="'+X(1).toFixed(1)+'" cy="'+Y(1).toFixed(1)+'" r="5"/>';
    h+='<text class="cx-txt-f" x="'+(X(1)+8).toFixed(1)+'" y="'+(Y(1)-8).toFixed(1)+'">'+escapar(num(d.l_nm)+' nm')+'</text>';
    h+='<text class="cx-txt" x="'+(x0+6)+'" y="'+(y0-4)+'">λ</text>';
    h+='<text class="cx-txt" x="'+x1+'" y="'+(y1+18)+'" text-anchor="end">'+escapar(T('eje_v'))+'</text>';
    $('g-db').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids.concat(sels));e.modo=modo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=escapar(num(d.l_m)).replace(/([⁻⁰¹²³⁴⁵⁶⁷⁸⁹]+)/,function(c){return '<sup style="font-size:.6em">'+c.replace(/./g,function(k){return k==='⁻'?'−':'⁰¹²³⁴⁵⁶⁷⁸⁹'.indexOf(k);})+'</sup>';})+' m';
    $('r-nota').textContent=d.aviso_rel?T('rel'):'';
    $('r-nm').textContent=num(d.l_nm)+' nm';
    $('r-p').textContent=num(d.p)+' kg·m/s';
    $('r-m').textContent=num(d.m)+' kg';
    $('r-v').textContent=num(d.v)+' m/s';
    $('r-beta').textContent=num(d.beta*100)+' %';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.l_m)+' m';},700);
  }
  ajustar();
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',sels,function(){ajustar();pintar();});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(sels),conK?['modo']:[]);pintar();
})();
