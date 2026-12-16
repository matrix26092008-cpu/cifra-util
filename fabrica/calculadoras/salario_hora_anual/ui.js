(function(){
  var ids=['importe','horas_semana','pagas'],voz=null,unidad='hora';
  function rango(){var c=conf('importe_'+unidad),n=$('c-importe'),s=$('s-importe');CFG.campos.importe=c;n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango||1;
    $('l-importe').textContent=T('importe_'+unidad);$('a-importe').textContent=T('ayuda_'+unidad);}
  CFG.campos.importe=conf('importe_hora');
  ids.forEach(iniciarCampo);parametrosUrl(ids,['unidad']);
  var rad=document.querySelector('input[name="unidad"]:checked');unidad=rad?rad.value:'hora';
  rango();ids.forEach(sincronizar);
  function barras(d){
    var filas=[['hora',d.hora],['semana',d.semana],['prorrateado',d.mensual_prorrateado],['anual',d.anual]],
      W=640,fila=34,H=filas.length*fila+8,ml=110,mr=120,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr)*Math.log(1+r[1])/Math.log(1+d.anual));
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(T('per_'+r[0]))+'</text>'
        +'<rect class="'+(k===3?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+dinero(r[1],r[1]<100?2:0)+'</text>';
    });
    $('g-per').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.unidad=unidad;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-anual').innerHTML=dinero(d.anual,0);
    $('r-nota').textContent=T('nota_cifra',{h:fmt(d.horas_anio,0)});
    $('r-hora').textContent=dinero(d.hora,2);$('r-paga').textContent=dinero(d.paga,2);
    $('r-prorrateado').textContent=dinero(d.mensual_prorrateado,2);$('r-semana').textContent=dinero(d.semana,2);
    barras(d);
    $('r-tabla').innerHTML=[['hora',d.hora],['semana',d.semana],['paga',d.paga],['prorrateado',d.mensual_prorrateado],['anual',d.anual]].map(function(r){return '<tr><td>'+escapar(T('per_'+r[0]))+'</td><td class="n">'+dinero(r[1],2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:dinero(d.anual,0),h:dinero(d.hora,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    if(r.value===unidad)return;unidad=r.value;var c=conf('importe_'+unidad);rango();$('c-importe').value=c.valor;sincronizar('importe');pintar();});});
  iniciarCopiar(ids,['unidad']);pintar();
})();
