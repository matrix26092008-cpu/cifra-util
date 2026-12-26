(function(){
  var ids=['rho','r','l','s'],todos=ids.concat(['urho']),voz=null;
  function modo(){var x=document.querySelector('input[name="modo"]:checked');return x?x.value:'r';}
  ids.forEach(iniciarCampo);
  parametrosUrl(todos,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e7||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d){
    /* R frente a L con ρ y S fijos: recta que pasa por el origen */
    var x0=34,y0=150,x1=300,y1=30,mx=(x0+x1)/2,my=(y0+y1)/2;
    $('g-res').innerHTML='<svg viewBox="0 0 320 180" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'"/><circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+16)+'">'+escapar(num(d.l_m)+' m · '+num(d.r_ohm)+' Ω')+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+18)+'" text-anchor="end">L (m)</text><text class="cx-txt" x="'+x0+'" y="'+(y1-10)+'">R (Ω)</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',todos);e.modo=m;
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var v={r:num(d.r_ohm)+' Ω',rho:num(d.rho_mm2)+' Ω·mm²/m',l:num(d.l_m)+' m',s:num(d.s_mm2)+' mm²'};
    $('r-etq').textContent=T('res_'+m);
    $('r-principal').textContent=v[m];
    $('r-r').textContent=v.r;$('r-rho').textContent=v.rho+' = '+num(d.rho_m)+' Ω·m';$('r-l').textContent=v.l;$('r-s').textContent=v.s;
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+m)+': '+v[m];},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',['urho'],pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(todos,['modo']);pintar();
})();
