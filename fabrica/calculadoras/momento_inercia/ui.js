(function(){
  var ids=['m','d'],radios=['forma'],voz=null;
  var FORMULA={punto:'I = m·r²',varilla_centro:'I = m·l²/12',varilla_extremo:'I = m·l²/3',disco:'I = m·r²/2',esfera:'I = 2·m·r²/5'};
  parametrosUrl(ids,radios);ids.forEach(iniciarCampo);
  function elegido(n){return document.querySelector('input[name="'+n+'"]:checked').value;}
  function n(v){var a=Math.abs(v);return (a>=1e9||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:5}).format(v):_formato({maximumSignificantDigits:5}).format(v);}
  /* Dibujo del cuerpo y de su eje de giro (línea discontinua o punto) */
  function grafico(f){
    var s='fill="none" stroke="var(--cx-suave)" stroke-width="2"',eje='fill="none" stroke="var(--cx-acento)" stroke-width="2.5"';
    var h='<svg viewBox="0 0 300 170" style="max-width:360px" role="img" aria-label="'+escapar(T('aria_'+f))+'">';
    var txt=function(x,y,t){return '<text class="cx-txt" x="'+x+'" y="'+y+'" text-anchor="middle">'+t+'</text>';};
    if(f==='punto'){h+='<path '+eje+' stroke-dasharray="6 4" d="M60 15V155"/><path '+s+' d="M60 85H220"/><circle cx="228" cy="85" r="9" style="fill:var(--cx-acento)"/>'+txt(140,76,'r')+txt(228,66,'m');}
    else if(f==='varilla_centro'||f==='varilla_extremo'){var x=f==='varilla_centro'?150:40;h+='<rect x="40" y="78" width="220" height="14" rx="4" '+s+'/><path '+eje+' stroke-dasharray="6 4" d="M'+x+' 25V145"/><path '+s+' d="M40 120H260M40 113V127M260 113V127"/>'+txt(205,138,'l')+txt(205,66,'m');}
    else if(f==='disco'){h+='<circle cx="150" cy="85" r="70" '+s+'/><path '+s+' d="M150 85H220"/><circle cx="150" cy="85" r="5" style="fill:var(--cx-acento)"/>'+txt(185,77,'r')+txt(150,125,'m');}
    else{h+='<circle cx="150" cy="85" r="70" '+s+'/><ellipse cx="150" cy="85" rx="70" ry="20" '+s+' stroke-dasharray="4 3"/><path '+eje+' stroke-dasharray="6 4" d="M150 4V166"/><path '+s+' d="M150 85H220"/>'+txt(185,77,'r')+txt(115,55,'m');}
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var f=elegido('forma');
    $('l-d').textContent=T('d_'+f);
    var e=leerCampos('c-',ids);e.forma=f;
    var r=detalle(e);
    if(r.error){mostrarError(r.error);return;}
    mostrarError('');
    var principal=n(r.i)+' kg·m²';
    $('r-principal').textContent=principal;
    $('r-nota').textContent=T('nota_'+f);
    $('r-f').textContent=FORMULA[f];
    $('r-doble').textContent=n(4*r.i)+' kg·m²';
    grafico(f);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent='I = '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="forma"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
