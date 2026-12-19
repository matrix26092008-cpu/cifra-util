(function(){
  var ids=['fecha','dias_convenio'],radios=['supuesto','sentido','mas_de_un_ano'],voz=null,DIAS=T('dias_semana').split(','),MESES=T('meses').split(',');
  iniciarCampo('dias_convenio');parametrosUrl(ids,radios);sincronizar('dias_convenio');
  if($('c-fecha').value==='')$('c-fecha').value=conf('fecha').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function largo(t){var p=t.split('-');return T('fecha_larga',{n:+p[2],m:MESES[+p[1]-1],a:p[0]});}
  function conDia(t,ds){return DIAS[ds-1]+' '+largo(t);}
  function linea(d){
    var W=640,H=84,ml=24,mr=24,y=40,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'" class="cx-eje"/>';
    if(d.dias===0){
      s+='<circle class="cx-a" cx="'+(W/2)+'" cy="'+y+'" r="8"/><text class="cx-txt-f" x="'+(W/2)+'" y="'+(y+30)+'" text-anchor="middle">'+escapar(largo(d.fecha_efectos))+'</text>';
    }else{
      s+='<rect class="cx-a" x="'+ml+'" y="'+(y-4)+'" width="'+(W-ml-mr)+'" height="8" rx="4"/>'
        +'<circle class="cx-c" cx="'+ml+'" cy="'+y+'" r="7"/><circle class="cx-a" cx="'+(W-mr)+'" cy="'+y+'" r="7" style="stroke:var(--cx-fondo);stroke-width:2"/>'
        +'<text class="cx-txt-f" x="'+ml+'" y="'+(y+30)+'" text-anchor="start">'+escapar(largo(d.fecha_comunicacion))+'</text>'
        +'<text class="cx-txt-f" x="'+(W-mr)+'" y="'+(y+30)+'" text-anchor="end">'+escapar(largo(d.fecha_efectos))+'</text>'
        +'<text class="cx-txt-f" x="'+(W/2)+'" y="'+(y-14)+'" text-anchor="middle">'+escapar(T('n_dias',{n:fmt(d.dias,0)}))+'</text>';
    }
    $('g-linea').innerHTML=s+'</svg>';
  }
  function pintar(){
    var sup=radio('supuesto'),sen=radio('sentido');
    $('b-mas').classList.toggle('cx-oculto',sup!=='temporal');
    $('b-conv').classList.toggle('cx-oculto',sup!=='dimision');
    $('l-fecha').textContent=T(sen==='efectos'?'fecha_efectos':'fecha_comunicacion');
    var e=leerCampos('c-',ids);e.supuesto=sup;e.sentido=sen;e.mas_de_un_ano=radio('mas_de_un_ano');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-dias').innerHTML=fmt(d.dias,0)+'<small>'+T(d.dias===1?'uni_dia':'uni_dias')+'</small>';
    $('r-nota').textContent=T(sup==='objetivo'?'nota_objetivo':(sup==='temporal'?(d.obligatorio?'nota_temporal':'nota_temporal_no'):(d.obligatorio?'nota_dimision':'nota_dimision_0')));
    $('r-com').textContent=conDia(d.fecha_comunicacion,d.dia_semana_comunicacion);
    $('r-efe').textContent=conDia(d.fecha_efectos,d.dia_semana_efectos);
    $('f-licencia').classList.toggle('cx-oculto',d.horas_licencia_semana===0);
    $('r-lic').textContent=T('horas',{h:fmt(d.horas_licencia_semana,0)});
    linea(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{n:fmt(d.dias,0),c:conDia(d.fecha_comunicacion,d.dia_semana_comunicacion),f:conDia(d.fecha_efectos,d.dia_semana_efectos)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[type="radio"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
