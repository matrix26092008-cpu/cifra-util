(function(){
  var ids=['m','m1','m2','E'],unis=['um','uE'],voz=null;
  var VE={E:['m','um'],m:['E','uE'],d:['m1','m2','um']};
  var UNI={j:'J',kwh:'kWh',ev:'eV',mev:'MeV',kg:'kg',u:'u'};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'E';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.concat(unis).forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e7||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:6}:{maximumSignificantDigits:a>=1e3?10:6}).format(x);}
  function con(k,x){return num(x)+' '+UNI[k];}
  function grafico(d){
    var W=320,H=190,x0=34,x1=286,y0=156,y1=34;
    $('g-em').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'"/>'
      +'<circle class="cx-c" cx="'+((x0+x1)/2)+'" cy="'+((y0+y1)/2)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+((x0+x1)/2+10)+'" y="'+((y0+y1)/2+16)+'">'+escapar(con('j',d.j))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y1-12)+'">E (J)</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(H-10)+'" text-anchor="end">'+escapar('m: '+con('kg',2*d.kg))+'</text></svg>';
  }
  function pintar(){
    var mo=modo(),e=leerCampos('c-',ids.concat(unis));e.modo=mo;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var k={E:'j',m:'kg',d:'mev'}[mo];
    $('r-etq').textContent=T('res_'+mo);
    $('r-principal').textContent=con(k,d.resultado);
    $('r-nota').textContent=mo==='m'?T('j')+': '+con('j',d.j):(mo==='d'?T('j')+': '+con('j',d.j):T('kwh')+': '+con('kwh',d.kwh));
    Object.keys(UNI).forEach(function(c){$('r-'+c).textContent=con(c,d[c]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+mo)+': '+con(k,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){$('c-um').value=modo()==='d'?'u':'kg';ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
