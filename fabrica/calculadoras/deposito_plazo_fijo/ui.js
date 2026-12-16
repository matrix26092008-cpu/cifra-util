(function(){
  var ids=['capital','tipo','plazo_meses'];
  ids.forEach(iniciarCampo);parametrosUrl(ids,['clase']);ids.forEach(sincronizar);
  var voz=null;
  function clase(){var r=document.querySelector('input[name="clase"]:checked');return r?r.value:'tae';}
  function barras(d,cap){
    var tabla=d.tabla,t=tabla.length,W=640,H=250,ml=52,mr=8,mt=10,mb=28,max=d.intereses_brutos;
    var top=escala(max||1),paso=(W-ml-mr)/t,bw=Math.max(2,Math.min(34,paso*0.68)),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    var cada=Math.max(1,Math.ceil(t/8));
    tabla.forEach(function(r,k){
      var yt=Y(r.intereses),x=(X(k)-bw/2).toFixed(1);
      h+='<rect class="cx-a" x="'+x+'" y="'+yt.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-yt).toFixed(1)+'" rx="1.5"/>';
      if((k+1)%cada===0||k===t-1)h+='<text class="cx-txt" x="'+X(k).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.mes+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    var leer=$('r-leer');leer.textContent='';
    interactivo($('g-cont'),W,t,X,function(i){var r=tabla[i];return {x:X(i),texto:T('leer',{m:r.mes,i:dinero(r.intereses,2),t:dinero(cap+r.intereses,2)})};});
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.clase=clase();
    var tae=e.clase==='tae';
    $('e-tipo').textContent=T(tae?'tipo_tae':'tipo_tin');
    $('r-ayuda-clase').textContent=T(tae?'ayuda_tae':'ayuda_tin');
    $('r-etq-tae').textContent=T(tae?'res_tae':'res_tae_eq');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var cap=+e.capital;
    $('r-intereses').textContent=dinero(d.intereses_brutos,2);
    $('r-nota').textContent=T('nota_cifra',{m:fmt(+e.plazo_meses,0)});
    $('r-total').textContent=dinero(d.total_bruto,2);
    $('r-rentab').textContent=pct(d.rentabilidad_total,2);
    $('r-tae').textContent=pct(d.tae_equivalente,2);
    barras(d,cap);
    var paso=Math.max(1,Math.ceil(d.tabla.length/24));
    $('r-tabla').innerHTML=d.tabla.filter(function(r,k){return (k+1)%paso===0||k===d.tabla.length-1;}).map(function(r){return '<tr><td>'+r.mes+'</td><td class="n">'+dinero(r.intereses,2)+'</td><td class="n">'+dinero(cap+r.intereses,2)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:dinero(d.intereses_brutos,2),t:dinero(d.total_bruto,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="clase"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['clase']);pintar();
})();
