(function(){
  var ids=['ct','vt','vx','na','nb'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'acido';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function grafico(d,m){
    var W=320,H=116,x0=4,L=W-8,tope=Math.max(d.mmol_t,d.mmol_x);
    var val=m==='acido'?T('base'):T('acido'),inc=m==='acido'?T('acido'):T('base');
    function barra(y,v,cl,txt){return '<text class="cx-txt" x="'+x0+'" y="'+(y-6)+'">'+escapar(txt)+'</text><rect class="'+cl+'" x="'+x0+'" y="'+y+'" width="'+(v/tope*L).toFixed(1)+'" height="22" rx="3"/>';}
    $('g-val').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +barra(24,d.mmol_t,'cx-b',val+': '+num(d.mmol_t)+' mmol')
      +barra(84,d.mmol_x,'cx-a',inc+': '+num(d.mmol_x)+' mmol')+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    $('l-ct').textContent=T(m==='acido'?'ct_base':'ct_acido');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var etq=T(m==='acido'?'r_acido':'r_base'),txt=num(d.cx)+' '+T('u_c');
    $('r-etq').textContent=etq;
    $('r-principal').textContent=txt;
    $('r-nota').textContent=T('nota');
    $('r-mmol_t').textContent=num(d.mmol_t)+' mmol';
    $('r-mmol_x').textContent=num(d.mmol_x)+' mmol';
    $('r-prop').textContent=num(Number(e.na))+' : '+num(Number(e.nb));
    grafico(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+txt+'.';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
