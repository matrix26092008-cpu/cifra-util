(function(){
  var ids=['m1','u1','m2','u2'],radios=['tipo'],voz=null;
  parametrosUrl(ids,radios);ids.forEach(iniciarCampo);
  function elegido(n){return document.querySelector('input[name="'+n+'"]:checked').value;}
  function n(v){var a=Math.abs(v);if(a<1e-12)v=0;return (a>=1e9||(a<1e-4&&a>=1e-12))?_formato({notation:'scientific',maximumSignificantDigits:5}).format(v):_formato({maximumSignificantDigits:5}).format(v);}
  /* Dos filas (antes y después): el cuerpo 1 a la izquierda; la flecha indica sentido y módulo de la velocidad */
  function grafico(e,d){
    var vmax=Math.max(Math.abs(+e.u1),Math.abs(+e.u2),Math.abs(d.v1),Math.abs(d.v2))||1;
    function cuerpo(x,y,i,v){
      var h='<rect x="'+(x-18)+'" y="'+(y-18)+'" width="36" height="36" rx="6" fill="none" stroke="'+(i===1?'var(--cx-acento)':'var(--cx-suave)')+'" stroke-width="2.5"/><text class="cx-txt" x="'+x+'" y="'+(y+4)+'" text-anchor="middle">'+i+'</text>';
      var L=Math.abs(v)/vmax*55,s=v<0?-1:1,y2=y-30;
      if(L>1){var x1=x-s*L/2,x2=x+s*L/2;h+='<path fill="none" stroke="var(--cx-suave)" stroke-width="2" d="M'+x1.toFixed(1)+' '+y2+'H'+x2.toFixed(1)+'M'+(x2-s*7).toFixed(1)+' '+(y2-5)+'L'+x2.toFixed(1)+' '+y2+'L'+(x2-s*7).toFixed(1)+' '+(y2+5)+'"/>';}
      return h+'<text class="cx-txt" x="'+x+'" y="'+(y+34)+'" text-anchor="middle">'+n(v)+' m/s</text>';
    }
    var junto=elegido('tipo')==='inelastico';
    var h='<svg viewBox="0 0 320 232" style="max-width:420px" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<text class="cx-txt" x="4" y="14">'+escapar(T('antes'))+'</text>'+cuerpo(90,62,1,+e.u1)+cuerpo(230,62,2,+e.u2)
      +'<text class="cx-txt" x="4" y="130">'+escapar(T('despues'))+'</text>'+cuerpo(junto?142:90,178,1,d.v1)+cuerpo(junto?178:230,178,2,d.v2);
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.tipo=elegido('tipo');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal='v₁ = '+n(d.v1)+' m/s ; v₂ = '+n(d.v2)+' m/s';
    $('r-principal').textContent=principal;
    $('r-nota').textContent=T(e.tipo==='elastico'?'nota_elastico':'nota_inelastico');
    $('r-p').textContent=n(d.p)+' kg·m/s';
    $('r-antes').textContent=n(d.ec_antes)+' J';
    $('r-despues').textContent=n(d.ec_despues)+' J';
    $('r-perdida').textContent=n(d.perdida)+' J';
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
