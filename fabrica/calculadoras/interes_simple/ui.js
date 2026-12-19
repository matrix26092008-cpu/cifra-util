(function(){
  var ids=['capital','tipo','anios'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(d,c){
    var n=d.anual.length,W=640,H=230,ml=56,mr=10,mt=10,mb=28,top=escala(d.capital_final),
      X0=function(k){return ml+(k)/n*(W-ml-mr);},Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},
      bw=Math.max(2,(W-ml-mr)/n*0.7);
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(n/10));
    d.anual.forEach(function(r,i){
      var x=X0(i)+((W-ml-mr)/n-bw)/2,yc=Y(c),yt=Y(r.saldo);
      h+='<rect class="cx-a" x="'+x.toFixed(1)+'" y="'+yc.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+(H-mb-yc).toFixed(1)+'"/>'
        +'<rect class="cx-b" x="'+x.toFixed(1)+'" y="'+yt.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,yc-yt).toFixed(1)+'"/>';
      if((r.anio%cada===0)||r.anio===1)h+='<text class="cx-txt" x="'+(x+bw/2).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.anio+'</text>';
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-total').innerHTML=dinero(d.interes_total,2);
    $('r-nota').textContent=T('nota_cifra',{a:fmt(d.anual.length,0)});
    $('r-anual').textContent=dinero(d.interes_anual,2);$('r-final').textContent=dinero(d.capital_final,2);
    barras(d,+e.capital);
    $('r-tabla').innerHTML=d.anual.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+dinero(r.interes_acum,2)+'</td><td class="n">'+dinero(r.saldo,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:dinero(d.interes_total,2),f:dinero(d.capital_final,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
