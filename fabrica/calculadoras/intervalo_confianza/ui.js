(function(){
  var ids=['media','sigma','n','exitos','confianza'],voz=null;
  ['tipo','metodo'].forEach(function(k){var v=conf(k).valor,r=v&&document.querySelector('input[name="'+k+'"][value="'+v+'"]');if(r)r.checked=true;});
  parametrosUrl(ids,['tipo','metodo']);ids.forEach(iniciarCampo);
  function radio(k){var r=document.querySelector('input[name="'+k+'"]:checked');return r?r.value:'';}
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function por(x){return _formato({style:'percent',maximumFractionDigits:2}).format(x);}
  function grafico(d,f){
    var W=640,H=90,ml=80,mr=80,X=function(v){return d.margen>0?ml+(v-d.inferior)/(d.superior-d.inferior)*(W-ml-mr):W/2;},h;
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<line class="cx-eje" x1="20" x2="'+(W-20)+'" y1="44" y2="44"/>';
    h+='<rect class="cx-b" opacity="0.35" x="'+X(d.inferior).toFixed(1)+'" y="30" width="'+Math.max(1,X(d.superior)-X(d.inferior)).toFixed(1)+'" height="28"/>';
    h+='<line class="cx-la" x1="'+X(d.estimacion).toFixed(1)+'" x2="'+X(d.estimacion).toFixed(1)+'" y1="20" y2="66"/>';
    h+='<text class="cx-txt-f" x="'+X(d.inferior).toFixed(1)+'" y="82" text-anchor="middle">'+escapar(f(d.inferior))+'</text>';
    if(d.margen>0)h+='<text class="cx-txt-f" x="'+X(d.superior).toFixed(1)+'" y="82" text-anchor="middle">'+escapar(f(d.superior))+'</text>';
    h+='<text class="cx-txt-f" x="'+X(d.estimacion).toFixed(1)+'" y="14" text-anchor="middle">'+escapar(f(d.estimacion))+'</text>';
    $('g-ic').innerHTML=h+'</svg>';
  }
  function pintar(){
    var tipo=radio('tipo')||'media',met=radio('metodo')||'wald',prop=tipo==='proporcion';
    ['media','sigma'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',prop);});
    ['exitos','metodo'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',!prop);});
    var e=leerCampos('c-',ids);e.tipo=tipo;e.metodo=met;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var f=prop?por:num,c=num(+e.confianza);
    $('r-etq').textContent=T(prop?'res_prop':'res_media',{c:c});
    $('r-principal').textContent=T('rango',{a:f(d.inferior),b:f(d.superior)});
    $('r-nota').textContent=T(prop?(met==='wilson'?'nota_wilson':'nota_wald'):'nota_media',{m:f(d.margen),z:num(d.z),e:f(d.estimacion)});
    $('r-est').textContent=f(d.estimacion);$('r-z').textContent=num(d.z);
    $('r-ee').textContent=f(d.error_estandar);$('r-margen').textContent=f((d.superior-d.inferior)/2);
    var av=prop&&met==='wald'&&(d.inferior<0||d.superior>1||d.margen===0);
    $('r-aviso').textContent=av?T('aviso_wald'):'';
    grafico(d,f);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-etq').textContent+': '+$('r-principal').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"],input[name="metodo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo','metodo']);pintar();
})();
