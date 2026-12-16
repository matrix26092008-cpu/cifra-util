(function(){
  var ids=['fecha_inicio','fecha_fin','dias'],voz=null,DIAS=T('dias_semana').split(','),MESES=T('meses').split(',');
  iniciarCampo('dias');parametrosUrl(ids,['modo','incluir_inicio']);sincronizar('dias');
  if($('c-fecha_inicio').value==='')$('c-fecha_inicio').value=conf('fecha_inicio').valor;
  if($('c-fecha_fin').value==='')$('c-fecha_fin').value=conf('fecha_fin').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function largo(t){var p=t.split('-'),i=+p[1]-1;return T('fecha_larga',{n:+p[2],m:MESES[i],a:p[0]});}
  function conDia(t,ds){return DIAS[ds-1]+' '+largo(t);}
  function linea(d,modo){
    var W=640,H=84,ml=24,mr=24,y=40,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var a=Date.parse(d.fecha_inicio),b=Date.parse(d.fecha_fin),lo=Math.min(a,b),hi=Math.max(a,b),span=Math.max(hi-lo,1),DIA=864e5;
    var X=function(t){return ml+(t-lo)/span*(W-ml-mr);};
    s+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'" class="cx-eje"/>';
    var ndias=span/DIA,paso=ndias<=21?1:(ndias<=120?7:(ndias<=800?30.4375:365.25)),k,x;
    for(k=0;k*paso*DIA<=span+1;k++){x=X(lo+k*paso*DIA);s+='<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="'+(y-5)+'" y2="'+(y+5)+'" class="cx-eje"/>';}
    s+='<rect class="cx-a" x="'+ml+'" y="'+(y-4)+'" width="'+(W-ml-mr)+'" height="8" rx="4"/>';
    s+='<circle class="cx-c" cx="'+X(a).toFixed(1)+'" cy="'+y+'" r="7"/><circle class="cx-a" cx="'+X(b).toFixed(1)+'" cy="'+y+'" r="7" style="stroke:var(--cx-fondo);stroke-width:2"/>';
    var izq=a<=b,ta=a===b?'':'',tx1=izq?'start':'end',tx2=izq?'end':'start';
    if(a===b){s+='<text class="cx-txt-f" x="'+(W/2)+'" y="'+(y+30)+'" text-anchor="middle">'+escapar(largo(d.fecha_inicio))+'</text>';}
    else{
      s+='<text class="cx-txt-f" x="'+X(a).toFixed(1)+'" y="'+(y+30)+'" text-anchor="'+(izq?'start':'end')+'">'+escapar(largo(d.fecha_inicio))+'</text>';
      s+='<text class="cx-txt-f" x="'+X(b).toFixed(1)+'" y="'+(y+30)+'" text-anchor="'+(izq?'end':'start')+'">'+escapar(largo(d.fecha_fin))+'</text>';
    }
    s+='<text class="cx-txt-f" x="'+(W/2)+'" y="'+(y-14)+'" text-anchor="middle">'+escapar(T('n_dias',{n:fmt(d.dias,0)}))+'</text>';
    $('g-linea').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=radio('modo'),e=leerCampos('c-',ids);e.modo=m;e.incluir_inicio=radio('incluir_inicio');
    $('b-fin').classList.toggle('cx-oculto',m!=='entre');
    $('b-dias').classList.toggle('cx-oculto',m!=='sumar');
    $('b-inc').classList.toggle('cx-oculto',m!=='entre');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-semanas').textContent=T('semanas',{s:fmt(d.semanas,0),d:fmt(d.dias_resto,0)});
    if(m==='entre'){
      $('e-principal').textContent=T('res_dias');
      $('r-principal').innerHTML=fmt(d.dias,0)+'<small>'+T(d.dias===1?'uni_dia':'uni_dias_r')+'</small>';
      $('r-nota').textContent=d.sentido<0?T('nota_invertida'):(d.sentido===0&&d.dias===0?T('nota_mismo'):T('nota_entre',{i:e.incluir_inicio==='1'?T('nota_incluido'):T('nota_excluido')}));
    }else{
      $('e-principal').textContent=T('res_fecha');
      $('r-principal').innerHTML='<span style="font-size:.5em">'+escapar(largo(d.fecha_fin))+'</span>';
      $('r-nota').textContent=T('nota_sumar',{d:DIAS[d.dia_semana_fin-1]});
    }
    $('r-inicio').textContent=conDia(d.fecha_inicio,d.dia_semana_inicio);
    $('r-fin').textContent=conDia(d.fecha_fin,d.dia_semana_fin);
    linea(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=m==='entre'?T('voz_entre',{n:fmt(d.dias,0)}):T('voz_sumar',{f:conDia(d.fecha_fin,d.dia_semana_fin)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"],input[name="incluir_inicio"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo','incluir_inicio']);pintar();
})();
