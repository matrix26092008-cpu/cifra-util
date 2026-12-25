(function(){
  var ids=['v','l','f'],unis=['uv','ul','uf'],MODOS=['v','l','f'],UNI={v:'uv',l:'ul',f:'uf'},voz=null;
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
  function nota(d){return T('t')+': '+num(d.t)+' s';}
  function filas(d){ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});$('r-t').textContent=num(d.t)+' s';}
  function grafico(d){
    var W=320,H=170,p=20,an=W-2*p,cy=78,a=45,pts=[],i;
    for(i=0;i<=120;i++)pts.push((p+an*i/120).toFixed(1)+','+(cy-a*Math.sin(4*Math.PI*i/120)).toFixed(1));
    var x1=p+an/8,x2=p+an*5/8,yc=cy-a-12;
    $('g-onda').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+cy+'" y2="'+cy+'"/>'
      +'<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>'
      +'<line class="cx-eje" x1="'+x1+'" x2="'+x2+'" y1="'+yc+'" y2="'+yc+'"/>'
      +'<circle class="cx-a" cx="'+x1+'" cy="'+(cy-a)+'" r="4"/><circle class="cx-a" cx="'+x2+'" cy="'+(cy-a)+'" r="4"/>'
      +'<text class="cx-txt-f" x="'+((x1+x2)/2)+'" y="'+(yc-5)+'" text-anchor="middle">'+escapar('λ = '+con('l',d.l))+'</text>'
      +'<text class="cx-txt" x="'+(W/2)+'" y="'+(H-12)+'" text-anchor="middle">'+escapar('T = '+num(d.t)+' s')+'</text></svg>';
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
