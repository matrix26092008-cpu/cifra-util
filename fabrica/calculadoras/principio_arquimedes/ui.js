(function(){
  var ids=['v','rc','rf','g'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  /* Recipiente y cuerpo: la parte del bloque bajo la superficie es la fracción sumergida calculada. */
  function dibujo(d){
    var s='var(--cx-suave)',nivel=70,lado=60,f=d.sumergido_pct/100;
    var y=d.estado==='flota'?nivel-lado*(1-f):(d.estado==='hunde'?190-lado:100),cy=y+lado/2;
    function flecha(x,y1,y2){var k=y2<y1?8:-8;return '<path d="M'+x+' '+y1+' V'+y2+' M'+(x-5)+' '+(y2+k)+' L'+x+' '+y2+' L'+(x+5)+' '+(y2+k)+'" style="fill:none;stroke:var(--cx-tinta);stroke-width:2"/>';}
    $('g-d').innerHTML='<svg viewBox="0 0 320 210" role="img" aria-label="'+escapar(T('graf_titulo')+': '+T('est_'+d.estado))+'">'
      +'<rect x="30" y="'+nivel+'" width="160" height="120" style="fill:var(--cx-acento);opacity:.14"/>'
      +'<path d="M30 30 V190 H190 V30" style="fill:none;stroke:'+s+';stroke-width:2"/>'
      +'<rect x="80" y="'+y.toFixed(1)+'" width="'+lado+'" height="'+lado+'" style="fill:var(--cx-sub);stroke:'+s+';stroke-width:2"/>'
      +'<line x1="30" x2="190" y1="'+nivel+'" y2="'+nivel+'" stroke="var(--cx-acento)" stroke-width="2"/>'
      +flecha(98,cy,cy-38)+flecha(122,cy,cy+38)
      +'<text class="cx-txt-f" x="200" y="60">'+escapar('E = '+num(d.empuje)+' N')+'</text>'
      +'<text class="cx-txt-f" x="200" y="84">'+escapar('P = '+num(d.peso)+' N')+'</text>'
      +'<text class="cx-txt" x="200" y="110">'+escapar('↑ E   ↓ P')+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.empuje)+' N';
    $('r-nota').textContent=T('est_'+d.estado);
    $('r-peso').textContent=num(d.peso)+' N';$('r-aparente').textContent=num(d.aparente)+' N';
    $('r-sumergido').textContent=num(d.sumergido_pct)+' %';$('r-vsum').textContent=num(d.v_sum)+' L';$('r-etotal').textContent=num(d.empuje_total)+' N';
    dibujo(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.empuje)+' N. '+T('est_'+d.estado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
