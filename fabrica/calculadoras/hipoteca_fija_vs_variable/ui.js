(function(){
  var ids=['capital','anios','tipo_fijo','euribor','diferencial'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function signo(x,d){return (x>=0?'+':'−')+dinero(Math.abs(x),d===undefined?2:d);}
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var igual=Math.abs(d.diferencia_mensual)<0.005;
    $('r-dif').innerHTML=(igual?dinero(0,2):signo(d.diferencia_mensual))+'<small>'+T('por_mes')+'</small>';
    $('r-nota').textContent=igual?T('nota_igual'):(d.diferencia_mensual>0?T('nota_var_mas'):T('nota_var_menos'));
    $('r-fija').textContent=dinero(d.cuota_fija,2)+T('por_mes');
    $('r-variable').textContent=dinero(d.cuota_variable,2)+T('por_mes');
    $('r-tipo').textContent=fmt(d.tipo_variable,2)+' %';
    $('r-total').textContent=igual?dinero(0,0):signo(d.diferencia_total,0);
    $('r-equilibrio').textContent=fmt(d.euribor_equilibrio,2)+' %';
    var filas=[{etq:T('barra_fija'),v:d.cuota_fija,clase:'cx-c'}];
    d.escenarios.forEach(function(q){
      if(q.cuota===null)return;
      var s=q.desplazamiento===0?T('barra_tu_euribor'):(q.desplazamiento>0?'+':'−')+Math.abs(q.desplazamiento)+' '+T('punto');
      filas.push({etq:T('barra_var',{s:s}),v:q.cuota,clase:q.desplazamiento===0?'cx-a':'cx-b'});
    });
    var W=640,ml=180,mr=90,fila=38,H=14+filas.length*fila,mx=0,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f){mx=Math.max(mx,f.v);});
    filas.forEach(function(f,i){
      var y=8+i*fila,w=Math.max(2,(W-ml-mr)*f.v/(mx*1.05));
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text><rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+dinero(f.v,0)+'</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:dinero(d.cuota_fija,2),v:dinero(d.cuota_variable,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
