(function(){
  var ids=['cuenta','propina_pct','personas'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(d){
    var W=640,H=230,ml=52,mr=8,mt=10,mb=28,t=d.tabla.length,max=0;
    d.tabla.forEach(function(r){max=Math.max(max,r.total);});
    var top=escala(max||1),paso=(W-ml-mr)/t,bw=Math.min(54,paso*0.55),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cuenta=d.total-d.propina;
    d.tabla.forEach(function(r,k){
      var x=(X(k)-bw/2).toFixed(1),yc=Y(cuenta),yt=Y(r.total);
      h+='<rect class="cx-b" x="'+x+'" y="'+yc.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-yc).toFixed(1)+'" rx="1.5"/>';
      if(r.total>cuenta)h+='<rect class="cx-a" x="'+x+'" y="'+yt.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,yc-yt).toFixed(1)+'" rx="1.5"/>';
      h+='<text class="cx-txt" x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.pct+' %</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;$('r-leer').textContent='';
    interactivo($('g-cont'),W,t,X,function(i){var r=d.tabla[i];return {x:X(i),texto:T('leer',{p:r.pct,t:dinero(r.total,2),q:dinero(r.por_persona,2)})};});
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-pp').textContent=dinero(d.por_persona,2);
    $('r-nota').textContent=T('nota_cifra');
    $('r-total').textContent=dinero(d.total,2);$('r-propina').textContent=dinero(d.propina,2);
    $('r-cuenta-pp').textContent=dinero(d.cuenta_por_persona,2);$('r-propina-pp').textContent=dinero(d.propina_por_persona,2);
    barras(d);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.pct+' %</td><td class="n">'+dinero(r.propina,2)+'</td><td class="n">'+dinero(r.total,2)+'</td><td class="n">'+dinero(r.por_persona,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.por_persona,2),t:dinero(d.total,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
