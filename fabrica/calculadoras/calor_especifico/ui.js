(function(){
  var ids=['q','m','c','dt'],uni={q:'J',m:'kg',c:'J/(kg·°C)',dt:'°C'},voz=null;
  var EJ={q:250800,m:2,c:4180,dt:30};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'q';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){var m=modo();ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);if(poner)$('c-'+k).value=EJ[k];sincronizar(k);});}
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d){
    /* Recta Q frente a ΔT para la masa y el calor específico actuales: el punto marca el caso calculado. */
    var W=320,H=200,p=34,cx=W/2,cy=H/2,dx=(W/2-p)/2,dy=(H/2-p)/2;
    var sx=d.dt<0?-1:d.dt>0?1:0,px=cx+sx*dx,py=cy-sx*dy;
    $('g-cal').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+cy+'" y2="'+cy+'"/><line class="cx-eje" x1="'+cx+'" x2="'+cx+'" y1="'+p+'" y2="'+(H-p)+'"/>'
      +'<line class="cx-la" x1="'+p+'" y1="'+(H-p)+'" x2="'+(W-p)+'" y2="'+p+'"/>'
      +'<circle class="cx-a" cx="'+px+'" cy="'+py+'" r="5"/>'
      +'<text class="cx-txt" x="'+(W-p)+'" y="'+(cy+16)+'" text-anchor="end">ΔT</text>'
      +'<text class="cx-txt" x="'+(cx+6)+'" y="'+(p-8)+'">Q</text>'
      +'<text class="cx-txt-f" x="'+(W/2)+'" y="'+(H-10)+'" text-anchor="middle">'+escapar(con('dt',d.dt)+' · '+con('q',d.q))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d[m]);
    $('r-nota').textContent=T('q')+': '+num(d.kj)+' kJ';
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d[m]);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
