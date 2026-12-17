(function(){
  var ids=['fecha_inicio','fecha_fin','festivos_extra'],voz=null,MESES=T('meses').split(',');
  parametrosUrl(ids,['extremos']);
  if($('c-fecha_inicio').value==='')$('c-fecha_inicio').value=conf('fecha_inicio').valor;
  if($('c-fecha_fin').value==='')$('c-fecha_fin').value=conf('fecha_fin').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'11';}
  function barras(d){
    var n=d.meses.length,W=640,fila=26,H=n*fila+8,ml=96,mr=70,max=1,h,k;
    d.meses.forEach(function(m){if(m[1]>max)max=m[1];});
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.meses.forEach(function(m,i){
      var y=i*fila+4,w=m[1]>0?Math.max(2,(W-ml-mr)*m[1]/max):0,p=m[0].split('-');
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+escapar(MESES[+p[1]-1]+' '+p[0])+'</text>'
        +'<rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+15)+'">'+fmt(m[1],0)+'</text>';
    });
    $('g-meses').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),x=radio('extremos');
    e.incluir_inicio=x.charAt(0);e.incluir_fin=x.charAt(1);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=fmt(d.habiles,0)+'<small>'+T(d.habiles===1?'uni_dia':'uni_dias')+'</small>';
    $('r-nota').textContent=d.sentido<0?T('nota_invertida'):T('nota');
    $('r-naturales').textContent=fmt(d.naturales,0);
    $('r-finde').textContent=fmt(d.fines_semana,0);
    $('r-festivos').textContent=fmt(d.festivos,0);
    $('r-extras').textContent=fmt(d.extras,0);
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{n:fmt(d.habiles,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="extremos"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['extremos']);pintar();
})();
