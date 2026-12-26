(function(){
  var ids=['t','l','a'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'t';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){var m=modo();$('f-t').classList.toggle('cx-oculto',m!=='t');$('f-l').classList.toggle('cx-oculto',m!=='l');ids.forEach(sincronizar);}
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:4}:{maximumSignificantDigits:4}).format(x);}
  /* Forma del espectro de Planck en función de λ/λmáx, con el máximo en 1 (es la misma para toda temperatura). */
  function forma(x){var c=4.965114231744276;return Math.pow(x,-5)*(Math.exp(c)-1)/(Math.exp(c/x)-1);}
  function grafico(d){
    var W=320,H=180,x0=10,x1=310,y0=145,alto=120,p='',i,x;
    for(i=1;i<=120;i++){x=4*i/120;p+=(i===1?'M':'L')+(x0+(x1-x0)*x/4).toFixed(1)+' '+(y0-alto*forma(x)).toFixed(1);}
    var xm=x0+(x1-x0)/4;
    var h='<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/>'
      +'<line stroke="var(--cx-suave)" stroke-dasharray="4 3" x1="'+xm+'" x2="'+xm+'" y1="'+(y0-alto)+'" y2="'+y0+'"/>'
      +'<path class="cx-la" fill="none" style="fill:none" d="'+p+'"/>'
      +'<text class="cx-txt-f" x="'+xm+'" y="'+(y0+16)+'" text-anchor="middle">'+escapar(num(d.longitud_onda_nm))+' nm</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(num(4*d.longitud_onda_nm))+' nm</text>';
    $('g-cn').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar($('r-graf-titulo').textContent)+'">'+h+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var etq=T(m==='t'?'exit':'temp'),principal=num(d.resultado)+(m==='t'?' W/m²':' K');
    $('r-etq').textContent=etq;$('r-principal').textContent=principal;
    $('l-temp').classList.toggle('cx-oculto',m==='l');$('l-exit').classList.toggle('cx-oculto',m==='t');
    $('r-temp').textContent=num(d.temperatura)+' K';
    $('r-lam').textContent=num(d.longitud_onda_nm)+' nm';
    $('r-exit').textContent=num(d.exitancia)+' W/m²';
    $('r-pot').textContent=num(d.potencia)+' W';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
