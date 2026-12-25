(function(){
  var ids=['m','v','d'],unis=['um','uv','ud'],MODOS=['d','m','v'],UNI={m:'um',v:'uv',d:'ud'},voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||a<1e-4?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function uni(u){var s=$('c-'+u);return s.options[s.selectedIndex].text;}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:MODOS[0];}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ajustar(){
    var m=modo();
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);sincronizar(k);});
  }
  ajustar();
  function con(k,x){return num(x)+' '+uni(UNI[k]);}
  function nota(d){return num(d.g_cm3)+' g/cm³ = '+num(d.kg_m3)+' kg/m³';}
  function filas(d){ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});$('r-kg_m3').textContent=num(d.kg_m3)+' kg/m³';}
  function grafico(d){
    var W=320,H=200,p=34,x=W-p,y=p,x0=p,y0=H-p,mx=(x0+x)/2,my=(y0+y)/2;
    $('g-den').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x+'" y2="'+y+'"/>'
      +'<circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+14)+'">'+escapar(con('v',d.v)+' · '+con('m',d.m))+'</text>'
      +'<text class="cx-txt" x="'+x+'" y="'+(y0+16)+'" text-anchor="end">'+escapar('V: '+con('v',2*d.v))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y-10)+'">'+escapar('m: '+con('m',2*d.m))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids.concat(unis));e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d[m]);
    $('r-nota').textContent=nota(d);
    filas(d);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d[m])+'. '+nota(d);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
