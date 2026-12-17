(function(){
  var campos=['demanda_calefaccion_kwh','demanda_acs_kwh','scop_propio'],sels=['tecnologia','sistema_anterior'],ids=campos.concat(sels),voz=null;
  campos.forEach(iniciarCampo);parametrosUrl(ids);campos.forEach(sincronizar);
  function barras(d){
    var filas=[{etq:T('graf_ant'),v:d.consumo_anterior,clase:'cx-b'},{etq:T('graf_bomba'),v:d.consumo_bomba,clase:'cx-a'}],
      max=Math.max(d.consumo_anterior,d.consumo_bomba)*1.3,W=640,fila=44,H=filas.length*fila+10,ml=140,mr=110,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){var y=6+i*fila,w=Math.max(2,(W-ml-mr)*f.v/max);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text><rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+fmt(f.v,0)+' kWh</text>';});
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    $('f-scop').classList.toggle('cx-oculto',$('c-tecnologia').value!=='propio');
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-bomba').innerHTML=fmt(d.consumo_bomba,0)+'<small> kWh/'+escapar(T('uni_anio'))+'</small>';
    $('r-nota').textContent=d.ahorro_kwh>=0?T('nota_ahorro',{p:fmt(d.ahorro_pct,0)}):T('nota_mas',{p:fmt(-d.ahorro_pct,0)});
    $('r-cal').textContent=fmt(d.consumo_bomba_calefaccion,0)+' kWh';
    $('f-acs').classList.toggle('cx-oculto',!(d.consumo_bomba_acs>0));
    $('r-acs').textContent=fmt(d.consumo_bomba_acs,0)+' kWh';
    $('r-ant').textContent=fmt(d.consumo_anterior,0)+' kWh ('+fmt(d.eficiencia_anterior_pct,0)+' %)';
    $('r-ahorro').textContent=(d.ahorro_kwh<0?'−':'')+fmt(Math.abs(d.ahorro_kwh),0)+' kWh';
    $('r-scop').textContent=fmt(d.scop_calefaccion,2)+(d.scop_acs!==null&&d.scop_acs!==d.scop_calefaccion?' / '+fmt(d.scop_acs,2)+' ('+T('acs')+')':'');
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{b:fmt(d.consumo_bomba,0),a:fmt(d.consumo_anterior,0)});},700);
  }
  campos.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',sels,pintar);
  iniciarCopiar(ids);pintar();
})();
