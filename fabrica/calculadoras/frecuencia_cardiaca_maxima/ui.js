(function(){
  var ids=['edad','fc_reposo'],voz=null,P=[50,60,70,80,90];
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function barras(d){
    var W=640,fila=26,H=P.length*fila+8,ml=52,mr=70,mx=d.fcmax,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    P.forEach(function(p,k){
      var v=d['p'+p],y=k*fila+4,w=(W-ml-mr)*v/mx;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+14)+'" text-anchor="end">'+p+' %</text><rect class="'+(k%2?'cx-b':'cx-a')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+14)+'">'+fmt(v,0)+'</text>';
    });
    $('g-fc').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-fcmax').innerHTML=fmt(d.fcmax,0)+'<small>'+T('uni_ppm')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-reserva').textContent=fmt(d.reserva,0)+' '+T('uni_ppm');
    barras(d);
    $('r-tabla').innerHTML=P.map(function(p){return '<tr><td>'+p+' %</td><td class="n">'+fmt(d['p'+p],0)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.fcmax,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
