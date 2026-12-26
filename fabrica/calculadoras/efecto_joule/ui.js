(function(){
  var ids=['r','i','v','t'],voz=null;
  function marcado(){var x=document.querySelector('input[name="modo"]:checked');return x?x.value:'';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var m=marcado();
    $('f-i').classList.toggle('cx-oculto',m!=='ri');$('f-v').classList.toggle('cx-oculto',m!=='rv');
    ids.forEach(sincronizar);
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  /* Recta Q = P·t desde 0 hasta el tiempo escrito. */
  function dibujo(d,t){
    var s='var(--cx-suave)',y=d.q_j>0?30:150;
    $('g-d').innerHTML='<svg viewBox="0 0 320 190" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<path d="M40 15 V150 H300" style="fill:none;stroke:'+s+';stroke-width:1.5"/>'
      +'<path d="M40 150 L280 '+y+' V150 Z" style="fill:var(--cx-acento);opacity:.14"/>'
      +'<line x1="40" y1="150" x2="280" y2="'+y+'" stroke="var(--cx-acento)" stroke-width="2.5"/>'
      +'<circle class="cx-a" cx="280" cy="'+y+'" r="5"/>'
      +'<text class="cx-txt-f" x="280" y="18" text-anchor="end">'+escapar('Q = '+num(d.q_j)+' J')+'</text>'
      +'<text class="cx-txt" x="40" y="170" text-anchor="middle">0</text>'
      +'<text class="cx-txt" x="280" y="170" text-anchor="middle">'+escapar('t = '+num(t)+' s')+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.modo=marcado();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal=num(d.q_j)+' J';
    $('r-principal').textContent=principal;
    $('r-p').textContent=num(d.p_w)+' W';$('r-kj').textContent=num(d.q_kj)+' kJ';$('r-kwh').textContent=num(d.q_kwh)+' kWh';
    $('r-otro').textContent=e.modo==='ri'?T('simbolo_v')+' = '+num(d.v_v)+' V':'I = '+num(d.i_a)+' A';
    dibujo(d,Number(e.t));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
