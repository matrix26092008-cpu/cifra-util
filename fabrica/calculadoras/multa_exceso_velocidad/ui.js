(function(){
  var ids=['limite','velocidad'],radios=['margen'],voz=null,LIM=[20,30,40,50,60,70,80,90,100,110,120,130],sel=$('c-limite');
  LIM.forEach(function(l){var o=document.createElement('option');o.value=l;o.textContent=l+' km/h';sel.appendChild(o);});
  sel.value=conf('limite').valor;
  iniciarCampo('velocidad');parametrosUrl(ids,radios);
  sincronizar('velocidad');
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function rango(t){return t.hasta===null?T('y_mas',{d:t.desde}):(t.desde+'–'+t.hasta);}
  function barras(d,actual){
    var W=640,H=250,ml=52,mr=8,mt=10,mb=44,t=d.tramos,top=escala(600),paso=(W-ml-mr)/t.length,bw=Math.min(70,paso*0.6),
        Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    t.forEach(function(r,k){
      var x=X(k),es=actual&&r.desde===d.desde;
      h+='<rect class="'+(es?'cx-a':'')+'" style="'+(es?'':'fill:var(--cx-gris)')+'" x="'+(x-bw/2).toFixed(1)+'" y="'+Y(r.multa).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-Y(r.multa)).toFixed(1)+'" rx="2"/>';
      h+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(Y(r.multa)-4).toFixed(1)+'" text-anchor="middle">'+r.multa+'</text>';
      h+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(H-24)+'" text-anchor="middle">'+rango(r)+'</text>';
      h+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+(r.puntos?T('pts',{p:r.puntos}):T('sin_pts'))+'</text>';
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.margen=radio('margen');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-multa').innerHTML=d.sancionado?dinero(d.multa,0):T('sin_multa');
    $('r-nota').textContent=d.sancionado?T(d.muy_grave?'nota_muy_grave':'nota_grave'):T('nota_sin',{c:d.velocidad_corregida,l:e.limite});
    $('r-corregida').textContent=fmt(d.velocidad_corregida,0)+' km/h'+(d.margen_kmh?T('menos_margen',{m:d.margen_kmh}):'');
    $('r-puntos').textContent=d.sancionado?(d.puntos?T('pts',{p:d.puntos}):T('sin_pts')):'—';
    $('r-pronto').textContent=d.sancionado?dinero(d.multa_pronto_pago,0):'—';
    $('r-minima').textContent=T('desde_kmh',{v:d.minima_sancionable});
    barras(d,d.sancionado);
    $('r-tabla').innerHTML=d.tramos.map(function(r){return '<tr><td>'+rango(r)+' km/h</td><td class="n">'+dinero(r.multa,0)+'</td><td class="n">'+r.puntos+'</td><td>'+T(r.calificacion==='grave'?'grave':'muy_grave')+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=d.sancionado?T('voz',{v:e.velocidad,l:e.limite,m:dinero(d.multa,0),p:d.puntos}):T('voz_sin',{v:e.velocidad,l:e.limite});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  sel.addEventListener('change',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="margen"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,radios);pintar();
})();
