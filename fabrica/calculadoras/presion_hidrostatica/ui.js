(function(){
  var ids=['h','p','rho','p0','g'],voz=null;
  function marcado(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var m=marcado();
    $('f-h').classList.toggle('cx-oculto',m!=='p');$('f-p').classList.toggle('cx-oculto',m!=='h');
    ids.forEach(sincronizar);
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  /* Depósito: la marca queda a media altura; las cifras son las del cálculo. */
  function dibujo(d,p0){
    var s='var(--cx-suave)';
    $('g-d').innerHTML='<svg viewBox="0 0 320 190" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<rect x="30" y="40" width="130" height="135" style="fill:var(--cx-acento);opacity:.14"/>'
      +'<path d="M30 20 V175 H160 V20" style="fill:none;stroke:'+s+';stroke-width:2"/>'
      +'<line x1="30" x2="160" y1="40" y2="40" stroke="var(--cx-acento)" stroke-width="2"/>'
      +'<line x1="55" x2="175" y1="130" y2="130" stroke="'+s+'" stroke-width="1.5" stroke-dasharray="4 3"/>'
      +'<path d="M55 40 V130 M50 48 L55 40 L60 48 M50 122 L55 130 L60 122" style="fill:none;stroke:'+s+';stroke-width:1.5"/>'
      +'<circle class="cx-a" cx="105" cy="130" r="6"/>'
      +'<text class="cx-txt-f" x="68" y="90">'+escapar('h = '+num(d.h)+' m')+'</text>'
      +'<text class="cx-txt" x="175" y="36">'+escapar('p₀ = '+num(p0)+' kPa')+'</text>'
      +'<text class="cx-txt-f" x="180" y="134">'+escapar('p = '+num(d.total_kpa)+' kPa')+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.modo=marcado();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal=e.modo==='p'?num(d.total_kpa)+' kPa':num(d.h)+' m';
    $('r-etq').textContent=T(e.modo==='p'?'res':'res_h');
    $('r-principal').textContent=principal;
    $('r-nota').textContent=T(e.modo==='p'?'nota_p':'nota_h');
    $('r-total').textContent=num(d.total_kpa)+' kPa';$('r-hidro').textContent=num(d.ph_kpa)+' kPa';$('r-prof').textContent=num(d.h)+' m';
    dibujo(d,Number(e.p0));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-etq').textContent+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
