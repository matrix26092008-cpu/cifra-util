(function(){
  var ids=['fecha','anio','semana'],voz=null,DIAS=T('dias_semana').split(','),MESES=T('meses').split(',');
  iniciarCampo('anio');iniciarCampo('semana');parametrosUrl(ids,['modo']);sincronizar('anio');sincronizar('semana');
  if($('c-fecha').value==='')$('c-fecha').value=conf('fecha').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function largo(t){var p=t.split('-');return T('fecha_larga',{n:+p[2],m:MESES[+p[1]-1],a:p[0]});}
  function corta(t){var p=t.split('-');return +p[2]+' '+MESES[+p[1]-1].slice(0,3);}
  function tira(d,hoy){
    var W=640,H=92,ml=10,mr=10,n=d.semanas_en_anio,paso=(W-ml-mr)/n,bw=Math.max(3,paso-2),s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{s:d.semana,n:n,a:d.anio_iso}))+'">',k;
    for(k=1;k<=n;k++){
      var x=ml+(k-1)*paso,sel=k===d.semana;
      s+='<rect class="'+(sel?'cx-a':'cx-b')+'" x="'+x.toFixed(1)+'" y="'+(sel?22:34)+'" width="'+bw.toFixed(1)+'" height="'+(sel?40:28)+'" rx="2"/>';
    }
    var cx=ml+(d.semana-0.5)*paso,anc=cx<90?'start':(cx>W-90?'end':'middle');
    s+='<text class="cx-txt-f" x="'+cx.toFixed(1)+'" y="14" text-anchor="'+anc+'">'+escapar(T('semana_n',{s:d.semana}))+'</text>';
    s+='<text class="cx-txt" x="'+ml+'" y="84">1</text><text class="cx-txt" x="'+(W-mr)+'" y="84" text-anchor="end">'+n+'</text>';
    $('g-anio').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=radio('modo'),e={modo:m};
    $('b-fecha').classList.toggle('cx-oculto',m!=='fecha');
    $('b-anio').classList.toggle('cx-oculto',m!=='semana');
    $('b-semana').classList.toggle('cx-oculto',m!=='semana');
    if(m==='fecha')e.fecha=$('c-fecha').value;else{e.anio=$('c-anio').value;e.semana=$('c-semana').value;}
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=d.semana;
    $('r-nota').textContent=m==='fecha'?T('nota_fecha',{d:DIAS[d.dia_semana-1],f:largo(e.fecha),a:d.anio_iso}):T('nota_semana',{a:d.anio_iso});
    $('r-lunes').textContent=largo(d.lunes);$('r-domingo').textContent=largo(d.domingo);
    $('r-semanas-anio').textContent=T('semanas_anio',{a:d.anio_iso,n:d.semanas_en_anio});
    tira(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:d.semana,a:d.anio_iso,l:largo(d.lunes),d:largo(d.domingo)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
