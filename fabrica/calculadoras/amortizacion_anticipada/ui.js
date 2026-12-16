(function(){
  var ids=['capital','meses','tin','amortiza'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function grafico(d,cap){
    var W=640,H=250,ml=52,mr=12,mt=10,mb=28,series=[d.saldos_actual,d.saldos_cuota,d.saldos_plazo],
      amax=Math.max(d.saldos_actual.length-1,1),top=escala(cap),
      X=function(a){return ml+a/amax*(W-ml-mr);},Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},
      estilos=['stroke:var(--cx-suave);fill:none;stroke-width:2;stroke-dasharray:5 4','stroke:var(--cx-acento);fill:none;stroke-width:2.5','stroke:var(--cx-tinta);fill:none;stroke-width:2.5'];
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y),cada=Math.max(1,Math.ceil(amax/8));
    for(var a=0;a<=amax;a+=cada)h+='<text class="cx-txt" x="'+X(a).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+a+'</text>';
    series.forEach(function(s,j){var p='';s.forEach(function(v,k){p+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(v).toFixed(1);});h+='<path d="'+p+'" style="'+estilos[j]+';stroke-linejoin:round;stroke-linecap:round"/>';});
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-saldo').innerHTML=h;
    var leer=$('r-leer');leer.setAttribute('data-defecto','');leer.textContent='';
    function v(s,i){return i<s.length?s[i]:0;}
    interactivo($('g-saldo-cont'),W,amax+1,X,function(i){return {x:X(i),texto:T('leer',{a:i,s0:dinero(v(d.saldos_actual,i),0),s1:dinero(v(d.saldos_cuota,i),0),s2:dinero(v(d.saldos_plazo,i),0)})};});
  }
  function plazoTxt(m){var a=Math.floor(m/12),r=m%12;return (a?(a===1?T('anio_1'):T('anios_n',{a:a}))+(r?' ':''):'')+(r||!a?(r===1?T('mes_1'):T('meses_n',{m:r})):'');}
  function pintar(){
    var cap=+$('c-capital').value;if(cap>0){$('s-amortiza').max=cap;pintarRango($('s-amortiza'));}
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-ahorro').innerHTML=dinero(d.ahorro_plazo,0)+'<small>'+escapar(T('max_ahorro'))+'</small>';
    $('r-nota').textContent=T('nota',{c:dinero(d.ahorro_cuota,0)});
    $('r-anios').textContent=T('en_anios',{x:fmt(d.meses_actual/12,1)});
    $('r-pct').textContent=cap>0?T('pct_amort',{x:fmt(+e.amortiza/cap*100,1)}):'';
    $('r-cuota').textContent=T('nueva_cuota',{c:dinero(d.cuota_nueva,2),r:dinero(d.reduccion_cuota,2)});
    $('r-cuota-ahorro').textContent=T('ahorro_int',{x:dinero(d.ahorro_cuota,2)});
    $('r-plazo').textContent=T('nuevo_plazo',{p:plazoTxt(d.meses_nuevos),a:plazoTxt(d.meses_ahorrados),c:dinero(d.cuota_actual,2)});
    $('r-plazo-ahorro').textContent=T('ahorro_int',{x:dinero(d.ahorro_plazo,2)});
    $('r-actual').textContent=dinero(d.cuota_actual,2);$('r-int-actual').textContent=dinero(d.intereses_actual,2);
    grafico(d,cap);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:dinero(d.ahorro_plazo,0),c:dinero(d.ahorro_cuota,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
