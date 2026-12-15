(function(){
  var ids=['precio','ahorro','anios','tin','ingresos','otras_deudas'],N=CFG.norma||null;
  if(N)$('b-ingresos').classList.remove('cx-oculto');
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  var voz=null;
  function grafSaldo(d){
    var pts=[{a:0,s:d.prestamo,i:0}].concat(d.anual.map(function(r){return {a:r.anio,s:r.saldo,i:r.intereses_acum};}));
    var W=640,H=250,ml=52,mr=12,mt=10,mb=28,n=pts.length,amax=pts[n-1].a||1,top=escala(Math.max(d.prestamo,d.intereses_totales));
    var X=function(a){return ml+a/amax*(W-ml-mr);},Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_saldo'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(amax/8));
    for(var a=0;a<=amax+1e-9;a+=cada)h+='<text class="cx-txt" x="'+X(a).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+fmt(a,0)+'</text>';
    var l1='',l2='';pts.forEach(function(p,k){l1+=(k?'L':'M')+X(p.a).toFixed(1)+' '+Y(p.s).toFixed(1);l2+=(k?'L':'M')+X(p.a).toFixed(1)+' '+Y(p.i).toFixed(1);});
    h+='<path class="cx-lb" d="'+l2+'"/><path class="cx-la" d="'+l1+'"/><line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-saldo').innerHTML=h;
    var leer=$('r-leer');leer.setAttribute('data-defecto','');leer.textContent='';
    interactivo($('g-saldo-cont'),W,n,function(i){return X(pts[i].a);},function(i){var p=pts[i];return {x:X(p.a),texto:T('leer_saldo',{a:fmt(p.a,0),s:dinero(p.s,0),i:dinero(p.i,0)})};});
  }
  function normas(d,e){
    var h='',pr=+e.precio,ah=+e.ahorro;
    if(N&&N.pmi_pct&&pr>0&&ah/pr*100<N.pmi_pct)h+='<div class="cx-indicador fuera"><p>'+T('ind_pmi',{x:fmt(ah/pr*100,1),l:N.pmi_pct})+'</p><small>'+T('ind_fuente_pmi')+'</small></div>';
    if(N&&d.esfuerzo_pct!==null){
      var fuera=N.limite&&d.esfuerzo_pct>N.limite;
      h+='<div class="cx-indicador'+(fuera?' fuera':'')+'"><p>'+T('ind_esfuerzo',{x:'<b>'+pct(d.esfuerzo_pct,1)+'</b>'})+'</p>';
      if(N.limite)h+='<p>'+T(fuera?'ind_supera':'ind_dentro',{l:fmt(N.limite,N.limite%1?1:0)})+'</p>';
      if(N.anios_max&&+e.anios>N.anios_max)h+='<p>'+T('ind_anios',{a:N.anios_max})+'</p>';
      h+='<small>'+T('ind_fuente')+'</small></div>';
    }else if(N&&N.anios_max&&+e.anios>N.anios_max){h+='<div class="cx-indicador fuera"><p>'+T('ind_anios',{a:N.anios_max})+'</p><small>'+T('ind_fuente')+'</small></div>';}
    $('r-normas').innerHTML=h;
  }
  function pintar(){
    var pr=+$('c-precio').value;if(pr>0){$('s-ahorro').max=pr;pintarRango($('s-ahorro'));}
    var e=leerCampos('c-',ids);if(!N){delete e.ingresos;delete e.otras_deudas;}
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-cuota').innerHTML=dinero(d.cuota,2)+'<small>'+escapar(T('por_mes'))+'</small>';
    $('r-nota').textContent=T('n_cuotas',{n:fmt(d.meses,0)});
    $('r-prestamo').textContent=dinero(d.prestamo,2);$('r-intereses').textContent=dinero(d.intereses_totales,2);$('r-total').textContent=dinero(d.total_pagado,2);
    $('r-pct-ahorro').textContent=T('pct_aporte',{x:fmt(100-d.pct_financiado,1)});
    var pc=d.total_pagado>0?d.prestamo/d.total_pagado*100:100;
    $('r-pc').textContent=pct(pc,1);$('r-pi').textContent=pct(100-pc,1);
    $('g-split').innerHTML='<i style="width:'+pc.toFixed(2)+'%;background:var(--cx-acento)"></i><i style="width:'+(100-pc).toFixed(2)+'%;background:var(--cx-suave);opacity:.55"></i>';
    if(d.prestamo>0)grafSaldo(d);else $('g-saldo').innerHTML='';
    $('r-tabla').innerHTML=d.anual.map(function(r){return '<tr><td>'+fmt(r.anio,r.anio%1?1:0)+'</td><td class="n">'+dinero(r.saldo,0)+'</td><td class="n">'+dinero(r.intereses_acum,0)+'</td></tr>';}).join('');
    normas(d,e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:dinero(d.cuota,2),i:dinero(d.intereses_totales,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
