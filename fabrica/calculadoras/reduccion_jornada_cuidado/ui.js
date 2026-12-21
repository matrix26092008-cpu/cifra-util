(function(){
  var ids=['jornada_diaria','horas_reducidas','dias_semana','salario_mensual'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);
  function limites(){
    var j=+$('c-jornada_diaria').value,s=$('s-horas_reducidas');
    if(j>=1){s.min=j/8;s.max=j/2;s.step=0.25;pintarRango(s);}
    $('a-horas').textContent=j>=1?T('ayuda_horas_rango',{a:fmt(j/8,2),b:fmt(j/2,2)}):T('ayuda_horas');
  }
  limites();ids.forEach(sincronizar);
  function barras(d){
    var W=640,H=130,ml=4,mr=4,jor=d.horas_dia_nueva/(1-d.fraccion),w=W-ml-mr,a=w*(1-d.fraccion);
    function fila(y,txtA,txtB){
      return '<rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+Math.max(a-1,1).toFixed(1)+'" height="26" rx="3"/>'
        +'<rect style="fill:var(--cx-gris)" x="'+(ml+a).toFixed(1)+'" y="'+y+'" width="'+Math.max(w-a,1).toFixed(1)+'" height="26" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+a/2).toFixed(1)+'" y="'+(y+44)+'" text-anchor="middle">'+txtA+'</text>'
        +'<text class="cx-txt-f" x="'+(ml+a+(w-a)/2).toFixed(1)+'" y="'+(y+44)+'" text-anchor="middle">'+txtB+'</text>';
    }
    $('g-barra').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +fila(8,fmt(d.horas_dia_nueva,2)+' '+T('uni_h'),fmt(jor-d.horas_dia_nueva,2)+' '+T('uni_h'))+'</svg>';
  }
  function pintar(){
    limites();
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-salario').innerHTML=dinero(d.salario_reducido,2)+'<small>'+T('por_mes')+'</small>';
    $('r-nota').textContent=T('nota_cifra',{p:fmt(d.porcentaje_reduccion,1)});
    $('r-pct').textContent=fmt(d.porcentaje_reduccion,1)+' %';
    $('r-hdia').textContent=fmt(d.horas_dia_nueva,2)+' '+T('uni_h');
    $('r-hsem').textContent=T('de_a',{a:fmt(d.horas_semana_actual,2),b:fmt(d.horas_semana_nueva,2)});
    $('r-perdida').textContent=dinero(d.perdida_mensual,2)+T('por_mes');
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:dinero(d.salario_reducido,2),p:fmt(d.porcentaje_reduccion,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
