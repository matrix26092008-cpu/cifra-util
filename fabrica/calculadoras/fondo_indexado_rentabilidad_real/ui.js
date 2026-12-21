(function(){
  var ids=['capital_inicial','aportacion','anios','rentabilidad','inflacion'];
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  var voz=null;
  function barras(tabla){
    var W=640,H=250,ml=52,mr=8,mt=10,mb=28,t=tabla.length,max=0;
    tabla.forEach(function(r){max=Math.max(max,r.nominal,r.real);});
    var top=escala(max||1),paso=(W-ml-mr)/t,bw=Math.max(2,Math.min(34,paso*0.68)),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(t/8));
    tabla.forEach(function(r,k){
      var x=(X(k)-bw/2).toFixed(1),w=bw.toFixed(1);
      h+='<rect class="cx-b" x="'+x+'" y="'+Y(Math.max(0,r.nominal)).toFixed(1)+'" width="'+w+'" height="'+Math.max(0,Y(0)-Y(Math.max(0,r.nominal))).toFixed(1)+'" rx="1.5"/>';
      h+='<rect class="cx-a" x="'+x+'" y="'+Y(Math.max(0,r.real)).toFixed(1)+'" width="'+w+'" height="'+Math.max(0,Y(0)-Y(Math.max(0,r.real))).toFixed(1)+'" rx="1.5"/>';
      if((k+1)%cada===0||k===t-1)h+='<text class="cx-txt" x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.anio+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    $('r-leer').textContent='';
    interactivo($('g-cont'),W,t,X,function(i){var r=tabla[i];return {x:X(i),texto:T('leer',{a:r.anio,n:dinero(r.nominal,0),r:dinero(r.real,0),p:dinero(r.aportado,0)})};});
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-real').textContent=dinero(d.valor_real,2);
    $('r-nota').textContent=T('nota_cifra',{a:fmt(d.tabla.length,0)});
    $('r-nominal').textContent=dinero(d.capital_final,2);
    $('r-aportado').textContent=dinero(d.total_aportado,2);
    $('r-perdida').textContent=dinero(d.perdida_inflacion,2);
    $('r-tipo-bde').textContent=pct(d.tipo_real_bde,2);
    $('r-tipo-exacto').textContent=pct(d.tipo_real_exacto,2);
    barras(d.tabla);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.anio+'</td><td class="n">'+dinero(r.aportado,0)+'</td><td class="n">'+dinero(r.nominal,0)+'</td><td class="n">'+dinero(r.real,0)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:dinero(d.valor_real,2),n:dinero(d.capital_final,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
