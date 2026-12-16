(function(){
  var ids=['fecha_nacimiento','fecha_referencia'],voz=null;
  function hoy(){var d=new Date(),m=d.getMonth()+1,dd=d.getDate();return d.getFullYear()+'-'+(m<10?'0':'')+m+'-'+(dd<10?'0':'')+dd;}
  parametrosUrl(ids,[]);
  if($('c-fecha_nacimiento').value==='')$('c-fecha_nacimiento').value=conf('fecha_nacimiento').valor;
  if($('c-fecha_referencia').value==='')$('c-fecha_referencia').value=hoy();
  function plural(n,u,p){return fmt(n,0)+' '+T(n===1?u:p);}
  function barra(d){
    var W=640,ml=24,mr=24,y=34,f=Math.min(1,d.dias_en_este_anio/Math.max(1,d.dias_en_este_anio+d.dias_hasta_cumple)),w=(W-ml-mr)*f;
    var s='<svg viewBox="0 0 '+W+' 80" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+(W-ml-mr)+'" height="14" rx="7"/>'
      +'<rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="14" rx="7"/>'
      +'<text class="cx-txt-f" x="'+ml+'" y="'+(y+36)+'">'+escapar(T('ult_cumple'))+'</text>'
      +'<text class="cx-txt-f" x="'+(W-mr)+'" y="'+(y+36)+'" text-anchor="end">'+escapar(T('prox_cumple'))+'</text>'
      +'<text class="cx-txt-f" x="'+(W/2)+'" y="'+(y-10)+'" text-anchor="middle">'+escapar(T('porcentaje',{p:fmt(f*100,0)}))+'</text></svg>';
    $('g-anio').innerHTML=s;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=fmt(d.anios,0)+'<small>'+T(d.anios===1?'u_anio':'u_anios')+'</small>';
    $('r-nota').textContent=T('nota',{a:plural(d.anios,'u_anio','u_anios'),m:plural(d.meses,'u_mes','u_meses'),d:plural(d.dias,'u_dia','u_dias')});
    $('r-meses').textContent=plural(d.meses_totales,'u_mes','u_meses');
    $('r-dias-tot').textContent=plural(d.dias_totales,'u_dia','u_dias');
    $('r-semanas').textContent=plural(d.semanas_totales,'u_semana','u_semanas');
    $('r-cumple').textContent=d.dias_hasta_cumple===0?T('hoy_cumple'):plural(d.dias_hasta_cumple,'u_dia','u_dias');
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:plural(d.anios,'u_anio','u_anios'),m:plural(d.meses,'u_mes','u_meses'),d:plural(d.dias,'u_dia','u_dias')});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  $('c-hoy').addEventListener('click',function(){$('c-fecha_referencia').value=hoy();pintar();});
  iniciarCopiar(ids,[]);pintar();
})();
