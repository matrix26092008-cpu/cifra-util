(function(){
  var num=['descanso_min','dias_semana'],ids=['entrada','salida'].concat(num),voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);num.forEach(sincronizar);
  function hm(min){var t=Math.round(min),h=Math.floor(t/60),m=t%60;return T('hm',{h:fmt(h,0),m:(m<10?'0':'')+fmt(m,0)});}
  function linea(d,desc){
    var W=640,ml=4,mr=4,a=W-ml-mr,wd=a*Math.min(desc,d.bruto_min-1)/d.bruto_min,wt=a-wd,
      s='<svg viewBox="0 0 '+W+' 64" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<rect class="cx-a" x="'+ml+'" y="8" width="'+Math.max(1,wt).toFixed(1)+'" height="26" rx="4"/>'
      +(desc>0?'<rect class="cx-b" x="'+(ml+wt).toFixed(1)+'" y="8" width="'+Math.max(2,wd).toFixed(1)+'" height="26" rx="4"/>':'')
      +'<text class="cx-txt-f" x="'+ml+'" y="54">'+escapar($('c-entrada').value)+'</text><text class="cx-txt-f" x="'+(W-mr)+'" y="54" text-anchor="end">'+escapar($('c-salida').value)+'</text>';
    $('g-dia').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var desc=+e.descanso_min||0;
    $('r-dia').textContent=hm(d.minutos_dia);
    $('r-nota').textContent=T('nota_cifra',{d:fmt(d.horas_dia,2)});
    $('r-decimal').textContent=fmt(d.horas_dia,2)+' h';
    $('r-presencia').textContent=hm(d.bruto_min);
    $('r-semana').textContent=hm(d.horas_semana*60)+' ('+fmt(d.horas_semana,2)+' h)';
    var ind=$('r-indicador'),fuera=d.supera_9_h||d.supera_40_h;ind.classList.toggle('fuera',fuera);
    $('r-ind-txt').textContent=d.supera_9_h&&d.supera_40_h?T('ind_ambos'):d.supera_9_h?T('ind_9'):d.supera_40_h?T('ind_40'):T('ind_ok');
    linea(d,desc);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{d:hm(d.minutos_dia),s:fmt(d.horas_semana,2)});},700);
  }
  num.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',['entrada','salida'],pintar);
  iniciarCopiar(ids);pintar();
})();
