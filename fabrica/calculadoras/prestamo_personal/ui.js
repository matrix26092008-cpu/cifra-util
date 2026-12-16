(function(){
  var ids=['importe','meses','tin','comision'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function grafico(d){
    var W=640,H=250,ml=52,mr=12,mt=10,mb=28,a=d.anual,n=a.length,top=escala(Math.max.apply(null,a.map(function(r){return r.capital+r.intereses;}))),
      paso=(W-ml-mr)/n,bw=Math.min(40,paso*0.7),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},cx=function(k){return ml+paso*(k+0.5);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    a.forEach(function(r,k){
      var yc=Y(r.capital),yi=Y(r.capital+r.intereses);
      h+='<rect class="cx-a" x="'+(cx(k)-bw/2).toFixed(1)+'" y="'+yc.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,H-mb-yc).toFixed(1)+'"/>'
        +'<rect class="cx-b" x="'+(cx(k)-bw/2).toFixed(1)+'" y="'+yi.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,yc-yi).toFixed(1)+'"/>';
      if(n<=12||k%Math.ceil(n/10)===0)h+='<text class="cx-txt" x="'+cx(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.anio+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-anual').innerHTML=h;
    var leer=$('r-leer');leer.setAttribute('data-defecto','');leer.textContent='';
    interactivo($('g-anual-cont'),W,n,cx,function(i){var r=a[i];return {x:cx(i),texto:T('leer',{a:r.anio,c:dinero(r.capital,0),i:dinero(r.intereses,0),s:dinero(r.saldo,0)})};});
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-cuota').innerHTML=dinero(d.cuota,2)+'<small>'+escapar(T('por_mes'))+'</small>';
    $('r-nota').textContent=T('n_cuotas',{n:fmt(d.n_cuotas,0)});
    $('r-anios').textContent=T('en_anios',{x:fmt(d.n_cuotas/12,1)});
    $('r-importe').textContent=dinero(+e.importe,2);$('r-intereses').textContent=dinero(d.intereses_totales,2);
    $('r-comision').textContent=dinero(d.comision,2);$('r-coste').textContent=dinero(d.coste_total,2);$('r-total').textContent=dinero(d.total_pagado,2);
    grafico(d);
    $('r-tabla').innerHTML=d.anual.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+dinero(r.capital,0)+'</td><td class="n">'+dinero(r.intereses,0)+'</td><td class="n">'+dinero(r.saldo,0)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.cuota,2),i:dinero(d.intereses_totales,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
