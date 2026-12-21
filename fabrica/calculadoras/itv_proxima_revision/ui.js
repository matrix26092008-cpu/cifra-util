(function(){
  var ids=['tipo','fecha_matriculacion','fecha_ultima_itv','vencimiento_anterior'],voz=null,MESES=T('meses').split(',');
  parametrosUrl(ids);
  if($('c-fecha_matriculacion').value==='')$('c-fecha_matriculacion').value=conf('fecha_matriculacion').valor;
  if(!new URLSearchParams(location.search).has('fecha_ultima_itv'))$('c-fecha_ultima_itv').value=conf('fecha_ultima_itv').valor;
  function largo(t){var p=t.split('-');return T('fecha_larga',{n:+p[2],m:MESES[+p[1]-1],a:p[0]});}
  function corta(t){var p=t.split('-');return p[2]+'/'+p[1]+'/'+p[0];}
  function frase(m){return m===6?T('f6'):m===12?T('f12'):m===24?T('f24'):T('fm',{m:m});}
  function serie(e,d){
    var f=[{fecha:d.proxima,edad:null,frec:d.frecuencia_meses}],ult=d.proxima,i,x;
    for(i=0;i<5;i++){x=detalle({tipo:e.tipo,fecha_matriculacion:e.fecha_matriculacion,fecha_ultima_itv:ult});if(x.error)break;f.push({fecha:x.proxima,frec:x.frecuencia_meses});ult=x.proxima;}
    return f;
  }
  function linea(f){
    var W=640,H=110,ml=30,mr=30,y=44,n=f.length,paso=(W-ml-mr)/(n-1||1),h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'"><line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'"/>';
    f.forEach(function(r,k){
      var x=ml+paso*k;
      h+='<circle class="'+(k===0?'cx-a':'')+'" style="'+(k===0?'':'fill:var(--cx-gris)')+'" cx="'+x.toFixed(1)+'" cy="'+y+'" r="'+(k===0?9:6)+'"/>'
        +'<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y+30)+'" text-anchor="middle">'+r.fecha.slice(0,4)+'</text>'
        +'<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y-18)+'" text-anchor="middle">'+corta(r.fecha).slice(0,5)+'</text>';
    });
    $('g-linea').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(d.primera?'etq_primera':'etq_proxima');
    $('r-fecha').textContent=largo(d.proxima);
    $('r-nota').textContent=d.primera?T('nota_primera'):T('nota_proxima',{f:frase(d.frecuencia_meses),b:corta(d.base)});
    $('r-frec').textContent=frase(d.frecuencia_meses);
    $('r-edad').textContent=T('anios',{n:d.edad_anios});$('b-edad').classList.toggle('cx-oculto',!!d.primera);
    $('b-regla').classList.toggle('cx-oculto',!d.regla_30_dias);
    var f=serie(e,d);linea(f);
    $('r-tabla').innerHTML=f.map(function(r,k){
      var ed=r.fecha.slice(0,4)-e.fecha_matriculacion.slice(0,4);
      return '<tr><td>'+corta(r.fecha)+'</td><td class="n">'+ed+'</td><td>'+(k===0&&d.primera?T('primera_fila'):frase(r.frec))+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:largo(d.proxima)});},700);
  }
  ids.forEach(function(k){var el=$('c-'+k);el.addEventListener('input',pintar);el.addEventListener('change',pintar);});
  iniciarCopiar(ids);pintar();
})();
