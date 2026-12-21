(function(){
  var ids=['horas','minutos','decimal'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function hm(d){return d.segundos>0?T('hms',{h:fmt(d.horas,0),m:d.minutos,s:d.segundos}):T('hm',{h:fmt(d.horas,0),m:d.minutos});}
  function barra(d){
    var W=640,H=92,ml=24,mr=24,y=34,w=W-ml-mr,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',k,x;
    s+='<rect class="cx-b" x="'+ml+'" y="'+(y-9)+'" width="'+w+'" height="18" rx="9"/>';
    s+='<rect class="cx-a" x="'+ml+'" y="'+(y-9)+'" width="'+(w*d.fraccion).toFixed(1)+'" height="18" rx="9"/>';
    for(k=0;k<=4;k++){
      x=ml+w*k/4;
      s+='<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="'+(y+14)+'" y2="'+(y+22)+'" class="cx-eje"/>';
      s+='<text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y+38)+'" text-anchor="'+(k===0?'start':(k===4?'end':'middle'))+'">'+fmt(k*15,0)+' '+escapar(T('uni_min'))+'</text>';
      s+='<text class="cx-txt-f" x="'+x.toFixed(1)+'" y="'+(y+56)+'" text-anchor="'+(k===0?'start':(k===4?'end':'middle'))+'">'+fmt(k*0.25,2)+' '+escapar(T('uni_h'))+'</text>';
    }
    $('g-hora').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=radio('modo'),e=leerCampos('c-',ids);e.modo=m;
    $('b-horas').classList.toggle('cx-oculto',m!=='a_decimal');
    $('b-minutos').classList.toggle('cx-oculto',m!=='a_decimal');
    $('b-decimal').classList.toggle('cx-oculto',m!=='a_horas');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    if(m==='a_decimal'){
      $('e-principal').textContent=T('res_decimal');
      $('r-principal').innerHTML=fmt(d.decimal_2,2)+'<small>'+T('uni_h')+'</small>';
      $('r-nota').textContent=T('nota_decimal',{x:fmt(d.decimal,4)});
      $('e-r1').textContent=T('res_hm');$('r-1').textContent=hm(d);
    }else{
      $('e-principal').textContent=T('res_hm');
      $('r-principal').innerHTML='<span style="font-size:.6em">'+escapar(hm(d))+'</span>';
      $('r-nota').textContent=T('nota_horas');
      $('e-r1').textContent=T('res_dec2');$('r-1').textContent=fmt(d.decimal_2,2)+' '+T('uni_h');
    }
    $('r-min').textContent=fmt(d.minutos_totales,Math.abs(d.minutos_totales-Math.round(d.minutos_totales))<1e-9?0:2);
    $('r-seg').textContent=fmt(d.segundos_totales,0);
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=m==='a_decimal'?T('voz_decimal',{x:fmt(d.decimal_2,2)}):T('voz_horas',{t:hm(d)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
