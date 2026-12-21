(function(){
  var ids=['origen','destino','fecha','hora'],voz=null,ZS=CFG.zonas||[];
  ['origen','destino'].forEach(function(k){
    var s=$('c-'+k),h='';ZS.forEach(function(z){h+='<option value="'+z+'">'+escapar(T('z_'+z))+'</option>';});s.innerHTML=h;s.value=conf(k).valor;});
  $('c-fecha').value=conf('fecha').valor;$('c-hora').value=conf('hora').valor;
  parametrosUrl(ids,[]);
  ['origen','destino'].forEach(function(k){if(!$('c-'+k).value)$('c-'+k).value=conf(k).valor;});
  function aMin(t){var m=/^(\d{2}):(\d{2})$/.exec(t);return m?(+m[1]*60+ +m[2]):null;}
  function aHora(n){return (n<600?'0':'')+Math.floor(n/60)+':'+(n%60<10?'0':'')+(n%60);}
  function sincHora(){var n=aMin($('c-hora').value),s=$('s-hora');if(n!==null){s.value=Math.min(1425,Math.round(n/15)*15);pintarRango(s);}}
  sincHora();
  function hm(min){var a=Math.abs(min),h=Math.floor(a/60),m=a%60;return h+' '+T('uni_h')+(m?' '+m+' '+T('uni_min'):'');}
  function utc(min){var s=min<0?'−':'+',a=Math.abs(min),h=Math.floor(a/60),m=a%60;return 'UTC'+s+h+(m?':'+(m<10?'0':'')+m:'');}
  function fechaLarga(iso){var p=iso.split('-');return new Date(Date.UTC(+p[0],+p[1]-1,+p[2])).toLocaleDateString(CFG.locale,{timeZone:'UTC',weekday:'long',day:'numeric',month:'long',year:'numeric'});}
  function reloj(d,e){
    var W=640,ml=20,mr=20,H=150,ho=aMin(e.hora)/60,dif=d.diferencia_min/60,lo=Math.min(0,dif),hi=Math.max(24,24+dif),esc=(W-ml-mr)/(hi-lo);
    var X=function(h){return ml+(h-lo)*esc;},s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    function fila(y,desde,clase,nombre,blanco){
      s+='<rect class="'+clase+'" x="'+X(desde).toFixed(1)+'" y="'+y+'" width="'+(24*esc).toFixed(1)+'" height="26" rx="4"/>';
      for(var h=0;h<=24;h+=6){var x=X(desde+h);s+='<line class="cx-eje" x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="'+(y+26)+'" y2="'+(y+32)+'"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y+44)+'" text-anchor="middle">'+(h===24?'24':(h<10?'0':'')+h)+'</text>';}
      s+='<text class="cx-txt-f" x="'+(X(desde)+6).toFixed(1)+'" y="'+(y+17)+'"'+(blanco?' style="fill:#fff"':'')+'>'+escapar(nombre)+'</text>';
    }
    fila(10,0,'cx-a',T('z_'+e.origen),1);fila(80,dif,'cx-b',T('z_'+e.destino),0);
    var xm=X(ho);s+='<line x1="'+xm.toFixed(1)+'" x2="'+xm.toFixed(1)+'" y1="4" y2="'+(H-6)+'" stroke="currentColor" stroke-width="2" stroke-dasharray="4 3" class="cx-txt-f"/>';
    $('g-reloj').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-hora').innerHTML=escapar(d.hora_destino)+(d.dia_relativo?'<small>'+escapar(T(d.dia_relativo>0?'dia_sig':'dia_ant'))+'</small>':'');
    $('r-nota').textContent=d.ambigua?T('nota_ambigua'):T(d.dia_relativo>0?'nota_sig':(d.dia_relativo<0?'nota_ant':'nota_mismo'));
    $('r-dif').textContent=d.diferencia_min===0?T('dif_cero'):T(d.diferencia_min>0?'dif_adelante':'dif_atras',{h:hm(d.diferencia_min)});
    $('r-fecha').textContent=fechaLarga(d.fecha_destino);
    $('r-off-o').textContent=utc(d.desfase_origen_min);$('r-off-d').textContent=utc(d.desfase_destino_min);
    reloj(d,e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{o:T('z_'+e.origen),d:T('z_'+e.destino),h:d.hora_destino});},700);
  }
  ['origen','destino','fecha','hora'].forEach(function(k){var el=$('c-'+k);el.addEventListener('input',function(){if(k==='hora')sincHora();pintar();});el.addEventListener('change',function(){if(k==='hora')sincHora();pintar();});});
  $('s-hora').addEventListener('input',function(){$('c-hora').value=aHora(+$('s-hora').value);pintarRango($('s-hora'));pintar();});
  $('c-intercambiar').addEventListener('click',function(){var a=$('c-origen').value;$('c-origen').value=$('c-destino').value;$('c-destino').value=a;pintar();});
  iniciarCopiar(ids,[]);pintar();
})();
