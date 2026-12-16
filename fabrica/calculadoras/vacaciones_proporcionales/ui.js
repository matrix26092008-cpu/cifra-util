(function(){
  var ids=['dias_trabajados','anio','dias_anuales','dias_disfrutados'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(d){
    var W=640,fila=34,ml=170,mr=70,datos=[[T('b_anuales'),d.dias_anuales,'cx-b'],[T('b_generadas'),d.generadas,'cx-a'],[T('b_disfrutados'),d.disfrutados,'cx-c']];
    if(d.pendientes>0)datos.push([T('b_pendientes'),d.pendientes,'cx-a']);
    var max=Math.max.apply(null,datos.map(function(x){return x[1];}))||1,H=datos.length*fila+6,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    datos.forEach(function(x,k){var y=k*fila+4,w=Math.max(2,(W-ml-mr)*x[1]/max);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(x[0])+'</text><rect class="'+x[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="4"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+fmt(x[1],2)+'</text>';});
    $('g-vac').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-generadas').innerHTML=fmt(d.generadas,2)+'<small>'+escapar(T('uni_dias'))+'</small>';
    $('r-nota').textContent=T('nota_cifra',{x:fmt(d.dias_anio,0)});
    $('r-proporcion').textContent=pct(d.proporcion_pct,1);
    $('r-minimo').textContent=fmt(d.minimo_legal_proporcional,2)+' '+T('uni_dias');
    $('r-disfrutados').textContent=fmt(d.disfrutados,2)+' '+T('uni_dias');
    $('e-pendientes').textContent=T(d.pendientes<0?'res_exceso':'res_pendientes');
    $('r-pendientes').textContent=fmt(Math.abs(d.pendientes),2)+' '+T('uni_dias');
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{g:fmt(d.generadas,2),p:fmt(d.pendientes,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
