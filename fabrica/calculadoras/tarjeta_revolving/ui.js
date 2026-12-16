(function(){
  var ids=['deuda','cuota','tipo'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['tipo_es']);ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="tipo_es"]:checked');return r?r.value:'tae';}
  function duracion(m){
    var a=Math.floor(m/12),r=m%12;
    if(a<1)return T('t_meses',{m:fmt(m,0)});
    return r?T('t_anios_meses',{a:fmt(a,0),m:fmt(r,0)}):T('t_anios',{a:fmt(a,0)});
  }
  function grafSaldo(s,deuda){
    var W=640,H=240,ml=52,mr=12,mt=10,mb=28,n=s.length,mmax=n-1||1,top=escala(deuda);
    var X=function(m){return ml+m/mmax*(W-ml-mr);},Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_saldo'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(mmax/6));if(mmax>24){cada=Math.ceil(mmax/12/6)*12;}
    for(var m=0;m<=mmax+1e-9;m+=cada)h+='<text class="cx-txt" x="'+X(m).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+fmt(mmax>24?m/12:m,0)+'</text>';
    var l='';s.forEach(function(v,k){l+=(k?'L':'M')+X(k).toFixed(1)+' '+Y(v).toFixed(1);});
    h+='<path class="cx-la" d="'+l+'"/><line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-saldo').innerHTML=h;
    var leer=$('r-leer');leer.setAttribute('data-defecto',T(mmax>24?'eje_anios':'eje_meses'));leer.textContent=leer.getAttribute('data-defecto');
    interactivo($('g-saldo-cont'),W,n,function(i){return X(i);},function(i){return {x:X(i),texto:T('leer_saldo',{m:fmt(i,0),s:dinero(s[i],0)})};});
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.tipo_es=modo();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tiempo').innerHTML=fmt(d.meses,0)+'<small>'+escapar(T('uni_meses'))+'</small>';
    $('r-nota').textContent=T('nota_cifra',{t:duracion(d.meses)});
    $('r-intereses').textContent=dinero(d.intereses,2);$('r-total').textContent=dinero(d.total_pagado,2);
    $('r-ultima').textContent=dinero(d.ultima_cuota,2);$('r-mes1').textContent=dinero(d.interes_mes1,2);
    var pi=d.pct_intereses,pc=100-pi;
    $('r-pc').textContent=pct(pc,1);$('r-pi').textContent=pct(pi,1);
    $('g-split').innerHTML='<i style="width:'+pc.toFixed(2)+'%;background:var(--cx-acento)"></i><i style="width:'+pi.toFixed(2)+'%;background:var(--cx-suave);opacity:.55"></i>';
    var s=serie(e);if(s.saldos)grafSaldo(s.saldos,+e.deuda);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.meses,0),i:dinero(d.intereses,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo_es"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo_es']);pintar();
})();
