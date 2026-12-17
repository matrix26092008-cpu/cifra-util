(function(){
  var ids=['tasa'],voz=null,PCT=CFG.pct!==undefined?CFG.pct:' %';
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barras(tabla){
    var W=640,H=250,ml=52,mr=8,mt=10,mb=28,t=tabla.length,max=0;
    tabla.forEach(function(r){max=Math.max(max,r.aproximado,r.exacto);});
    var top=escala(max||1),paso=(W-ml-mr)/t,bw=Math.max(3,Math.min(18,paso*0.36)),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    tabla.forEach(function(r,k){
      var x=X(k);
      h+='<rect class="cx-a" x="'+(x-bw-1).toFixed(1)+'" y="'+Y(r.exacto).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-Y(r.exacto)).toFixed(1)+'" rx="1.5"/>';
      h+='<rect class="cx-b" x="'+(x+1).toFixed(1)+'" y="'+Y(r.aproximado).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0,Y(0)-Y(r.aproximado)).toFixed(1)+'" rx="1.5"/>';
      h+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.tasa+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    $('r-leer').textContent='';
    interactivo($('g-cont'),W,t,X,function(i){var r=tabla[i];return {x:X(i),texto:T('leer',{t:fmt(r.tasa,0),a:fmt(r.aproximado,1),e:fmt(r.exacto,1)})};});
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-aprox').innerHTML=fmt(d.aproximado,1)+'<small>'+T('anios_abrev')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-exacto').textContent=fmt(d.exacto,2)+' '+T('anios_abrev');
    $('r-dif').textContent=(d.diferencia>0?'+':'')+fmt(d.diferencia,2)+' '+T('anios_abrev');
    barras(d.tabla);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+fmt(r.tasa,0)+PCT+'</td><td class="n">'+fmt(r.aproximado,1)+'</td><td class="n">'+fmt(r.exacto,1)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{t:fmt(+$('c-tasa').value,2),a:fmt(d.aproximado,1),e:fmt(d.exacto,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
