(function(){
  var ids=['valor','de','a'],voz=null,EJ=CFG.ejemplo;
  function llenar(sel,v){sel.innerHTML=ORDEN.map(function(u){return '<option value="'+u+'">'+escapar(T('u_'+u))+'</option>';}).join('');sel.value=v;}
  llenar($('c-de'),EJ.de);llenar($('c-a'),EJ.a);$('c-valor').value=EJ.valor;
  parametrosUrl(ids);
  if(ORDEN.indexOf($('c-de').value)<0)$('c-de').value=EJ.de;
  if(ORDEN.indexOf($('c-a').value)<0)$('c-a').value=EJ.a;
  function nf(v){var a=Math.abs(v);if(a!==0&&(a>=1e12||a<1e-6))return _formato({notation:'scientific',maximumSignificantDigits:7}).format(v);
    return _formato(a>=1?{maximumFractionDigits:a>=1000?2:4}:{maximumSignificantDigits:6}).format(v);}
  function lab(x){var a=Math.abs(x);if(a!==0&&(a<1e-3||a>=1e6))return _formato({notation:'scientific',maximumSignificantDigits:3}).format(x);return _formato({maximumFractionDigits:3}).format(x);}
  var LIN='stroke="var(--cx-suave)" stroke-width="1"';
  /* cuatro escalas alineadas desde el cero absoluto: la línea vertical es la temperatura introducida */
  function regla(todas){
    var W=640,ml=40,L=W-2*ml,K=todas.K,tope=Math.max(500,K*1.25),H=40+ORDEN.length*46,h='';
    function X(k){return ml+Math.min(1,k/tope)*L;}
    ORDEN.forEach(function(u,i){
      var y=34+i*46,v0=desdeKelvin(0,u),v1=desdeKelvin(tope,u),p=escala(v1-v0).paso,k,x,v;
      h+='<text class="cx-txt-f" x="'+ml+'" y="'+(y-12)+'">'+escapar(T('s_'+u))+'</text><line '+LIN+' x1="'+ml+'" x2="'+(W-ml)+'" y1="'+y+'" y2="'+y+'"/>';
      for(k=Math.ceil(v0/p);k*p<=v1*(1+1e-9);k++){v=k*p;x=X((v-v0)/(v1-v0)*tope);h+='<line '+LIN+' x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="'+y+'" y2="'+(y+6)+'"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y+18)+'" text-anchor="middle">'+lab(v)+'</text>';}
      h+='<circle class="cx-a" cx="'+X(K).toFixed(1)+'" cy="'+y+'" r="5"/>';
    });
    h+='<rect class="cx-a" x="'+(X(K)-1).toFixed(1)+'" y="34" width="2" height="'+((ORDEN.length-1)*46)+'" opacity=".6"/>';
    return '<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),r=detalle(e);
    if(r.error){mostrarError(r.error);return;}
    mostrarError('');
    var ori=nf(Number(e.valor))+' '+T('s_'+e.de),des=nf(r.resultado)+' '+T('s_'+e.a);
    $('r-principal').innerHTML=nf(r.resultado)+'<small>'+escapar(T('s_'+e.a))+'</small>';
    $('r-nota').textContent=ori+' = '+des;
    $('r-todas').innerHTML=Object.keys(r.todas).map(function(u){return '<li><span>'+escapar(T('u_'+u))+'</span><b>'+escapar(nf(r.todas[u])+' '+T('s_'+u))+'</b></li>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:ori,r:des});},700);
    $('g-regla').innerHTML=regla(r.todas);
  }
  $('c-valor').addEventListener('input',pintar);
  escuchar('c-',['de','a'],pintar);
  $('c-invertir').addEventListener('click',function(){var t=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=t;pintar();});
  iniciarCopiar(ids);pintar();
})();
