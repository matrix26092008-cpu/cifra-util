(function(){
  var ids=[],voz=null;
  ['r','p'].forEach(function(p){[1,2,3].forEach(function(i){ids.push(p+i+'n',p+i+'h');});});
  ['b','f'].forEach(function(p){[1,2,3,4].forEach(function(i){ids.push(p+i+'n',p+i+'e');});});
  var conEnlaces=T('enlaces')==='si';
  parametrosUrl(ids,['modo']);
  if(!conEnlaces){$('f-modo').classList.add('cx-oculto');document.querySelector('input[name="modo"][value="f"]').checked=true;}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'f';}
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function kj(x){return num(x)+' kJ';}
  /* Modo enlaces a medio rellenar: faltan energías y ninguna de las escritas es errónea. */
  function faltanEnergias(e){
    var falta=false,mal=false;
    ['b','f'].forEach(function(p){[1,2,3,4].forEach(function(i){
      var n=e[p+i+'n'],v=e[p+i+'e'];if(!(Number(n)>0))return;
      if(v==='')falta=true;else if(!(Number(v)>0))mal=true;});});
    return falta&&!mal;
  }
  function pendiente(){
    mostrarError('');
    $('r-principal').textContent='—';
    $('r-nota').textContent=T('pide_enlaces');
    $('r-etq-a').textContent=T('suma_rotos');$('r-etq-b').textContent=T('suma_formados');
    ['r-a','r-b','r-dh'].forEach(function(k){$(k).textContent='—';});
    $('r-formula').textContent=T('formula_e');
    $('g-ent').innerHTML='';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('pide_enlaces');},700);
  }
  function grafico(d,m){
    /* Diagrama de niveles: reactivos y productos separados por ΔH. */
    var W=320,H=170,y0=d.dh<0?45:(d.dh>0?115:80),y1=d.dh<0?115:(d.dh>0?45:80);
    $('g-ent').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<line class="cx-la" x1="15" x2="135" y1="'+y0+'" y2="'+y0+'"/><line class="cx-la" x1="185" x2="305" y1="'+y1+'" y2="'+y1+'"/>'
      +'<line class="cx-lb" x1="135" y1="'+y0+'" x2="185" y2="'+y1+'"/>'
      +'<text class="cx-txt" x="75" y="'+(y0-8)+'" text-anchor="middle">'+escapar(T('g_reactivos'))+'</text>'
      +'<text class="cx-txt" x="245" y="'+(y1-8)+'" text-anchor="middle">'+escapar(T('g_productos'))+'</text>'
      +'<text class="cx-txt-f" x="160" y="'+(H-12)+'" text-anchor="middle">ΔH = '+escapar(kj(d.dh))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    ids.forEach(function(k){var el=$('c-'+k);if(el.validity&&el.validity.badInput)e[k]='x';});
    $('b-f').classList.toggle('cx-oculto',m!=='f');$('b-e').classList.toggle('cx-oculto',m!=='e');
    var d=detalle(e);
    document.querySelector('.cx-graf').classList.remove('cx-oculto');
    if(d.error){
      if(m==='e'&&d.error==='enlace'&&faltanEnergias(e)){pendiente();document.querySelector('.cx-graf').classList.add('cx-oculto');}
      else mostrarError(d.error);
      return;
    }
    mostrarError('');
    var nota=T(['nota_0','nota_exo','nota_endo'][d.tipo]);
    $('r-principal').textContent=kj(d.dh);
    $('r-nota').textContent=nota;
    $('r-etq-a').textContent=T(m==='f'?'suma_r':'suma_rotos');
    $('r-etq-b').textContent=T(m==='f'?'suma_p':'suma_formados');
    $('r-a').textContent=kj(d.suma_a);$('r-b').textContent=kj(d.suma_b);$('r-dh').textContent=kj(d.dh);
    $('r-formula').textContent=T(m==='f'?'formula_f':'formula_e');
    grafico(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+kj(d.dh)+'. '+nota;},700);
  }
  escuchar('c-',ids,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
