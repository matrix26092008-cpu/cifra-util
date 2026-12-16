(function(){
  var ids=['distancia_km','velocidad_kmh','horas','minutos','minutos_parada'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'tiempo';}
  function hm(min){var t=Math.round(min),h=Math.floor(t/60),m=t%60;return h>0?T('hm',{h:fmt(h,0),m:fmt(m,0)}):T('solo_min',{m:fmt(m,0)});}
  function viaje(d,parada){
    var W=640,H=64,ml=4,mr=4,total=d.tiempo_total_min,ancho=W-ml-mr,x=ml,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var k=0;k<d.tramos;k++){
      var w=ancho*d.tramo_min/total;
      s+='<rect class="cx-a" x="'+x.toFixed(1)+'" y="8" width="'+Math.max(1,w-1).toFixed(1)+'" height="26" rx="4"/>';
      x+=w;
      if(k<d.tramos-1&&parada>0){var p=ancho*parada/total;s+='<rect class="cx-b" x="'+x.toFixed(1)+'" y="8" width="'+Math.max(2,p-1).toFixed(1)+'" height="26" rx="3"/>';x+=p;}
    }
    s+='<text class="cx-txt-f" x="'+ml+'" y="54">0</text><text class="cx-txt-f" x="'+(W-mr)+'" y="54" text-anchor="end">'+escapar(hm(total))+'</text>';
    $('g-viaje').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    document.getElementById('b-velocidad').classList.toggle('cx-oculto',m!=='tiempo');
    document.getElementById('b-tiempo').classList.toggle('cx-oculto',m!=='velocidad');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var par=+e.minutos_parada||0;
    if(m==='tiempo'){
      $('e-principal').textContent=T('res_tiempo');$('r-principal').textContent=hm(d.tiempo_min);
      $('r-nota').textContent=T('nota_tiempo',{v:fmt(d.velocidad_kmh,0)});
      $('e-secundario').textContent=T('res_velocidad');$('r-secundario').textContent=fmt(d.velocidad_kmh,1)+' km/h';
    }else{
      $('e-principal').textContent=T('res_vel_media');$('r-principal').innerHTML=fmt(d.velocidad_kmh,1)+'<small>km/h</small>';
      $('r-nota').textContent=T('nota_vel',{t:hm(d.tiempo_min)});
      $('e-secundario').textContent=T('res_conduciendo');$('r-secundario').textContent=hm(d.tiempo_min);
    }
    $('r-paradas').textContent=d.paradas===0?T('sin_paradas'):fmt(d.paradas,0);
    $('r-tramo').textContent=fmt(d.tramo_km,0)+' km · '+hm(d.tramo_min);
    $('r-total').textContent=hm(d.tiempo_total_min);
    viaje(d,par);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{t:hm(d.tiempo_total_min),p:fmt(d.paradas,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
