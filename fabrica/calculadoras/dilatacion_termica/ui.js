(function(){
  var ids=['x0','coef','dt'],voz=null,U={lineal:['m','mm'],superficial:['m²','cm²'],volumetrica:['m³','L']};
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'lineal';}
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:7}).format(x);}
  function etiquetas(){
    var m=modo();
    $('e-x0').textContent=T('x0_'+m);$('u-x0').textContent=U[m][0];$('s-x0').setAttribute('aria-label',T('x0_'+m));
    $('e-coef').textContent=T(m==='volumetrica'?'coef_g':'coef_a');
    $('n-delta').textContent=T('res_'+m);$('n-final').textContent=T('final_'+m);
  }
  function grafico(d,dt,u){
    var sx=dt<0?-1:1,sy=d.resultado<0?-1:1,x0=sx<0?286:34,y0=sy<0?46:154,x1=x0+sx*230,y1=y0-sy*100;
    if(dt===0){x1=x0;}if(d.resultado===0){y1=y0;}
    $('g-x').innerHTML='<svg viewBox="0 0 320 200" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="34" x2="286" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="34" y2="166"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'"/>'
      +'<line x1="'+x1+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'" stroke="var(--cx-suave)" stroke-dasharray="4 3"/>'
      +'<circle class="cx-a" cx="'+x1+'" cy="'+y1+'" r="5"/>'
      +'<text class="cx-txt-f" x="160" y="18" text-anchor="middle">ΔT = '+escapar(num(dt)+' K → '+num(d.resultado)+' '+u)+'</text>'
      +'<text class="cx-txt" x="160" y="194" text-anchor="middle">'+escapar(T('eje'))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;etiquetas();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var u=U[m][1],principal=num(d.resultado)+' '+u;
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=principal;
    $('r-delta').textContent=num(d.variacion)+' '+U[m][0];
    $('r-final').textContent=num(d.final)+' '+U[m][0];
    $('r-coef').textContent=num(d.coef_usado)+' · 10⁻⁶ K⁻¹';
    $('r-rel').textContent=num(d.relativa)+' %';
    grafico(d,Number(e.dt),u);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+m)+': '+principal;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
