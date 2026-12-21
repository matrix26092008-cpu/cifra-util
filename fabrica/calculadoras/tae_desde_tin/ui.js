(function(){
  var ids=['importe','anios','tin','comisiones'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['pagos_anio']);ids.forEach(sincronizar);
  function freq(){var r=document.querySelector('input[name="pagos_anio"]:checked');return r?r.value:'12';}
  function barras(d){
    var W=640,fila=34,ml=150,mr=70,datos=[[T('b_tin'),d.tin,'cx-b'],[T('b_sin'),d.tae_sin_comisiones,'cx-c'],[T('b_tae'),d.tae,'cx-a']],
      max=Math.max.apply(null,datos.map(function(x){return x[1];}))||1,H=datos.length*fila+6,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    datos.forEach(function(x,k){var y=k*fila+4,w=Math.max(2,(W-ml-mr)*x[1]/max);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(x[0])+'</text><rect class="'+x[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="4"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+fmt(x[1],2)+' %</text>';});
    $('g-tae').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.pagos_anio=freq();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tae').innerHTML=fmt(d.tae,2)+'<small>% '+escapar(T('sufijo_res'))+'</small>';
    var dif=d.tae-d.tin;
    $('r-nota').textContent=T(dif>0.005?'n_dif':'n_igual',{x:fmt(dif,2)});
    $('r-tin').textContent=pct(d.tin,2);
    $('e-cuota').textContent=T('cuota_'+e.pagos_anio);
    $('r-cuota').textContent=dinero(d.cuota,2);$('r-intereses').textContent=dinero(d.intereses,2);$('r-coste').textContent=dinero(d.coste_total,2);
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{t:fmt(d.tae,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="pagos_anio"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['pagos_anio']);pintar();
})();
