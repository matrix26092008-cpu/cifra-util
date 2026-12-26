(function(){
  var ids=['q','m','l'],uni={q:'kJ',m:'kg',l:'kJ/kg'},voz=null;
  /* Ejemplo genérico de ejercicio (no es ninguna sustancia concreta). */
  var EJ={q:600,m:2,l:300};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'q';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){var m=modo();ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);if(poner)$('c-'+k).value=EJ[k];sincronizar(k);});}
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||a<1e-4?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d){
    /* Recta Q = m·L para el L actual: el punto marca el caso calculado, a media escala. */
    var W=320,H=200,p=34,px=(p+W-p)/2,py=(H-p+p)/2;
    $('g-cal').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo')+': '+con('m',d.m)+', '+con('q',d.q))+'">'
      +'<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+(H-p)+'" y2="'+(H-p)+'"/><line class="cx-eje" x1="'+p+'" x2="'+p+'" y1="'+p+'" y2="'+(H-p)+'"/>'
      +'<path d="M'+px+' '+py+'V'+(H-p)+'M'+px+' '+py+'H'+p+'" fill="none" stroke="var(--cx-suave)" stroke-dasharray="4 4"/>'
      +'<line class="cx-la" x1="'+p+'" y1="'+(H-p)+'" x2="'+(W-p)+'" y2="'+p+'"/>'
      +'<circle class="cx-a" cx="'+px+'" cy="'+py+'" r="5"/>'
      +'<text class="cx-txt" x="'+(W-p)+'" y="'+(H-p+16)+'" text-anchor="end">m</text>'
      +'<text class="cx-txt" x="'+(p+6)+'" y="'+(p-8)+'">Q</text>'
      +'<text class="cx-txt-f" x="'+(W/2)+'" y="'+(H-6)+'" text-anchor="middle">'+escapar(con('m',d.m)+' · '+con('q',d.q))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d[m]);
    $('r-nota').textContent=T('q')+': '+num(d.julios)+' J';
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d[m]);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
