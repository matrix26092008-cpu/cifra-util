(function(){
  var ids=['d1','d2','v1','p1','dz','rho','g'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  /* Esquema: anchos proporcionales a los diámetros; la altura no está a escala. */
  function dibujo(e,d){
    var s='var(--cx-suave)',D1=Number(e.d1),D2=Number(e.d2),dz=Number(e.dz),m=Math.max(D1,D2),
      a=Math.max(8,60*D1/m),b=Math.max(8,60*D2/m),y1=100+(dz>0?20:dz<0?-20:0),y2=100-(dz>0?20:dz<0?-20:0);
    var tubo='M10 '+(y1-a/2)+' H120 L200 '+(y2-b/2)+' H310 V'+(y2+b/2)+' H200 L120 '+(y1+a/2)+' H10 Z';
    $('g-d').innerHTML='<svg viewBox="0 0 320 200" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<path d="'+tubo+'" style="fill:var(--cx-acento);fill-opacity:.14;stroke:'+s+';stroke-width:2"/>'
      +'<text class="cx-txt-f" x="65" y="24" text-anchor="middle">1</text><text class="cx-txt-f" x="255" y="24" text-anchor="middle">2</text>'
      +'<text class="cx-txt" x="65" y="166" text-anchor="middle">'+escapar('v₁ = '+num(Number(e.v1))+' m/s')+'</text>'
      +'<text class="cx-txt" x="65" y="188" text-anchor="middle">'+escapar('p₁ = '+num(Number(e.p1))+' kPa')+'</text>'
      +'<text class="cx-txt" x="255" y="166" text-anchor="middle">'+escapar('v₂ = '+num(d.v2)+' m/s')+'</text>'
      +'<text class="cx-txt-f" x="255" y="188" text-anchor="middle">'+escapar('p₂ = '+num(d.p2_kpa)+' kPa')+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal=num(d.p2_kpa)+' kPa';
    $('r-principal').textContent=principal;
    $('r-v2').textContent=num(d.v2)+' m/s';$('r-q').textContent=num(d.q_ls)+' L/s';$('r-dp').textContent=num(d.dp_kpa)+' kPa';
    dibujo(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
