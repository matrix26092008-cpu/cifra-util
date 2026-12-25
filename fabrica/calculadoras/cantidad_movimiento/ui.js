(function(){
  var ids=['p','m','v','f','d','t'],uni={p:'kg·m/s',m:'kg',v:'m/s',f:'N',d:'N·s',t:'s',j:'N·s'},voz=null;
  var EJ={p:20,m:4,v:5,f:100,d:20,t:0.2},EXTRA=T('extra')==='1';
  var VE={p:['m','v'],m:['p','v'],v:['p','m'],j:['f','t'],f:['d','t']};
  if(!EXTRA){
    ['j','f'].forEach(function(k){$('o-'+k).classList.add('cx-oculto');var r=$('o-'+k).querySelector('input');r.disabled=true;r.checked=false;});
  }
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r&&!r.disabled?r.value:'p';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  var marcado=document.querySelector('input[name="modo"]:checked');
  if(!marcado||marcado.disabled){document.querySelector('input[name="modo"][value="p"]').checked=true;}
  function ajustar(poner){
    var ve=VE[modo()];
    ids.forEach(function(k){
      $('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);
      if(poner){$('c-'+k).value=EJ[k];}
      sincronizar(k);
    });
  }
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function ejes(tx,ty){
    return '<line class="cx-eje" x1="34" x2="286" y1="166" y2="166"/><line class="cx-eje" x1="34" x2="34" y1="34" y2="166"/>'
      +'<text class="cx-txt" x="286" y="182" text-anchor="end">'+escapar(tx)+'</text><text class="cx-txt" x="34" y="24">'+escapar(ty)+'</text>';
  }
  function svg(id,dentro){$(id).innerHTML='<svg viewBox="0 0 320 200" role="img" aria-label="'+escapar($('r-graf-titulo').textContent)+'">'+dentro+'</svg>';}
  function grafico(d,m){
    if(m==='j'||m==='f'){
      $('r-graf-titulo').textContent=T('graf_impulso');
      svg('g-cm','<rect x="34" y="66" width="190" height="100" fill="currentColor" fill-opacity="0.12"/>'
        +ejes(T('eje_t'),T('eje_f'))
        +'<line class="cx-la" x1="34" y1="66" x2="224" y2="66"/>'
        +'<text class="cx-txt-f" x="129" y="58" text-anchor="middle">'+escapar(con('f',d.fuerza))+'</text>'
        +'<text class="cx-txt-f" x="129" y="120" text-anchor="middle">'+escapar(con('j',d.impulso))+'</text>'
        +'<text class="cx-txt-f" x="224" y="160" text-anchor="end">'+escapar(con('t',d.tiempo))+'</text>');
    }else{
      $('r-graf-titulo').textContent=T('graf_titulo');
      svg('g-cm',ejes(T('eje_v'),T('eje_p'))
        +'<line class="cx-la" x1="34" y1="166" x2="262" y2="46"/>'
        +'<circle class="cx-a" cx="224" cy="66" r="5"/>'
        +'<text class="cx-txt-f" x="216" y="58" text-anchor="end">'+escapar(con('p',Math.abs(d.momento)))+'</text>'
        +'<text class="cx-txt-f" x="224" y="160" text-anchor="end">'+escapar(con('v',Math.abs(d.velocidad)))+'</text>');
    }
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var val={p:d.momento,m:d.masa,v:d.velocidad,f:d.fuerza,t:d.tiempo,j:d.impulso};
    $('r-etq').textContent=T(m==='j'?'j':m);
    $('r-principal').textContent=con(m,d.resultado);
    ['p','m','v','f','t','j'].forEach(function(k){
      $('l-'+k).classList.toggle('cx-oculto',val[k]===null||k===m);
      $('r-'+k).textContent=val[k]===null?'':con(k,val[k]);
    });
    grafico(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
