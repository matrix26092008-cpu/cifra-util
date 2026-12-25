(function(){
  var ids=['f','k','x'],uni={f:'N',k:'N/m',x:'m',e:'J'},voz=null;
  var EJ={f:20,k:200,x:0.1},EXTRA=T('extra')==='1';
  var VE={f:['k','x'],k:['f','x'],x:['f','k']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'f';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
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
  function grafico(d){
    var x=con('x',Math.abs(d.x)),f=con('f',Math.abs(d.fuerza));
    svg('g-hk',(EXTRA?'<polygon points="34,166 224,166 224,66" fill="currentColor" fill-opacity="0.12"/>':'')
      +ejes(T('eje_x'),T('eje_f'))
      +'<line class="cx-la" x1="34" y1="166" x2="262" y2="46"/>'
      +'<circle class="cx-a" cx="224" cy="66" r="5"/>'
      +'<text class="cx-txt-f" x="216" y="58" text-anchor="end">'+escapar(f)+'</text>'
      +'<text class="cx-txt-f" x="224" y="160" text-anchor="end">'+escapar(x)+'</text>');
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var val={f:d.fuerza,k:d.constante,x:d.x,e:EXTRA?d.energia:null};
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d.resultado);
    ['f','k','x','e'].forEach(function(k){
      $('l-'+k).classList.toggle('cx-oculto',val[k]===null||k===m);
      $('r-'+k).textContent=val[k]===null?'':con(k,val[k]);
    });
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
