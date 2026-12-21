(function(){
  var ids=['tamano','unidad_tamano','velocidad','unidad_velocidad','eficiencia'],voz=null;
  iniciarCampo('tamano');iniciarCampo('velocidad');iniciarCampo('eficiencia');
  $('c-unidad_tamano').value=conf('unidad_tamano').valor;$('c-unidad_velocidad').value=conf('unidad_velocidad').valor;
  parametrosUrl(ids);['tamano','velocidad','eficiencia'].forEach(sincronizar);
  function dur(s){
    if(s<1)return fmt(s*1000,0)+' ms';
    if(s<60)return fmt(s,s<10?1:0)+' s';
    var r=Math.round(s),h=Math.floor(r/3600),m=Math.floor((r%3600)/60),x=r%60;
    if(h>=48){var dd=Math.floor(h/24);return T('dias_h',{d:dd,h:h%24});}
    return ((h?h+' h ':'')+(m||h?m+' min ':'')+(h?'':x+' s')).replace(/\s+$/,'');
  }
  function barras(tabla){
    var W=640,H=240,ml=60,mr=8,mt=14,mb=28,n=tabla.length,max=0;
    tabla.forEach(function(r){max=Math.max(max,r.segundos);});
    var top=escala(max||1),paso=(W-ml-mr)/n,bw=Math.min(54,paso*0.55),Y=function(v){return mt+(1-v/top.tope)*(H-mt-mb);},X=function(k){return ml+paso*k+paso/2;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,top.tope,top.paso,Y);
    tabla.forEach(function(r,k){
      var x=X(k);
      h+='<rect class="cx-a" x="'+(x-bw/2).toFixed(1)+'" y="'+Y(r.segundos).toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(1,Y(0)-Y(r.segundos)).toFixed(1)+'" rx="2"/>';
      h+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+r.mbit_s+'</text>';
    });
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-barras').innerHTML=h;
    $('r-leer').textContent='';
    interactivo($('g-cont'),W,n,X,function(i){var r=tabla[i];return {x:X(i),texto:T('leer',{v:r.mbit_s,t:dur(r.segundos)})};});
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tiempo').textContent=dur(d.segundos);
    $('r-nota').textContent=T('nota_cifra',{t:fmt(d.horas,2)});
    $('r-seg').textContent=fmt(d.segundos,d.segundos<10?2:0)+' s';
    $('r-mbs').textContent=fmt(d.velocidad_efectiva_mb_s,2)+' MB/s';
    $('r-mbit').textContent=fmt(d.velocidad_efectiva_mbit_s,1)+' Mbit/s';
    barras(d.tabla);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.mbit_s+' Mbit/s</td><td class="n">'+dur(r.segundos)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{t:dur(d.segundos)});},700);
  }
  ['tamano','velocidad','eficiencia'].forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',['unidad_tamano','unidad_velocidad'],pintar);
  iniciarCopiar(ids);pintar();
})();
