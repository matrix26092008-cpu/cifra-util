(function(){
  var ids=['fecha_nacimiento','hijos'],radios=['monoparental','discapacidad'],voz=null,MESES=T('meses').split(',');
  iniciarCampo('hijos');parametrosUrl(ids,radios);sincronizar('hijos');
  if($('c-fecha_nacimiento').value==='')$('c-fecha_nacimiento').value=conf('fecha_nacimiento').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function largo(t){var p=t.split('-');return T('fecha_larga',{n:+p[2],m:MESES[+p[1]-1],a:p[0]});}
  function barra(d){
    var W=640,H=64,ml=4,mr=4,y=12,tot=d.semanas_por_persona,seg=[
      {w:d.semanas_obligatorias,c:'cx-a'},{w:d.semanas_hasta_12_meses,c:'cx-b'},{w:d.semanas_hasta_8_anios,c:'cx-c'},{w:d.semanas_ampliacion,c:'',s:'fill:var(--cx-gris)'}],
      x=ml,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    seg.forEach(function(s){
      if(!s.w)return;var w=(W-ml-mr)*s.w/tot;
      h+='<rect class="'+s.c+'" style="'+(s.s||'')+'" x="'+x.toFixed(1)+'" y="'+y+'" width="'+Math.max(w-2,1).toFixed(1)+'" height="22" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(x+w/2-1).toFixed(1)+'" y="'+(y+42)+'" text-anchor="middle">'+s.w+'</text>';
      x+=w;
    });
    $('g-barra').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);radios.forEach(function(r){e[r]=radio(r);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-semanas').innerHTML=fmt(d.semanas_por_persona,0)+'<small>'+T('uni_semanas')+'</small>';
    $('r-nota').textContent=T('nota_cifra',{d:fmt(d.dias_por_persona,0)});
    $('r-obl').textContent=T('con_fecha',{s:d.semanas_obligatorias,f:largo(d.fin_obligatorias)});
    $('r-12').textContent=T('con_fecha',{s:d.semanas_hasta_12_meses,f:largo(d.limite_12_meses)});
    $('r-8').textContent=T('con_fecha',{s:d.semanas_hasta_8_anios,f:largo(d.limite_8_anios)});
    $('r-ampl').textContent=T('sin_fecha',{s:d.semanas_ampliacion});
    $('b-ampl').classList.toggle('cx-oculto',d.semanas_ampliacion===0);
    $('r-familia').textContent=T('sin_fecha',{s:d.semanas_familia});
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:d.semanas_por_persona});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="monoparental"],input[name="discapacidad"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
