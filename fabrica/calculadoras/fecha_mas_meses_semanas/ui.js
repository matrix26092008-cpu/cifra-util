(function(){
  var ids=['fecha_inicio','meses','semanas','dias'],voz=null,DIAS=T('dias_semana').split(','),MESES=T('meses_nombres').split(',');
  ['meses','semanas','dias'].forEach(iniciarCampo);parametrosUrl(ids,['operacion']);['meses','semanas','dias'].forEach(sincronizar);
  if($('c-fecha_inicio').value==='')$('c-fecha_inicio').value=conf('fecha_inicio').valor;
  function radio(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function largo(t){var p=t.split('-'),i=+p[1]-1;return T('fecha_larga',{n:+p[2],m:MESES[i],a:p[0]});}
  function conDia(t,ds){return DIAS[ds-1]+' '+largo(t);}
  function linea(d){
    var W=640,H=96,ml=24,mr=24,y=44,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var a=Date.parse(d.fecha_inicio),b=Date.parse(d.fecha_fin),c=Date.parse(d.fecha_tras_meses),lo=Math.min(a,b),hi=Math.max(a,b),span=Math.max(hi-lo,1);
    var X=function(t){return ml+(t-lo)/span*(W-ml-mr);};
    s+='<line x1="'+ml+'" x2="'+(W-mr)+'" y1="'+y+'" y2="'+y+'" class="cx-eje"/>';
    s+='<rect class="cx-a" x="'+ml+'" y="'+(y-4)+'" width="'+(W-ml-mr)+'" height="8" rx="4"/>';
    if(c!==a&&c!==b)s+='<line x1="'+X(c).toFixed(1)+'" x2="'+X(c).toFixed(1)+'" y1="'+(y-12)+'" y2="'+(y+12)+'" class="cx-eje"/><text class="cx-txt-f" x="'+X(c).toFixed(1)+'" y="'+(y-18)+'" text-anchor="middle">'+escapar(T('tras_meses'))+'</text>';
    s+='<circle class="cx-c" cx="'+X(a).toFixed(1)+'" cy="'+y+'" r="7"/><circle class="cx-a" cx="'+X(b).toFixed(1)+'" cy="'+y+'" r="7" style="stroke:var(--cx-fondo);stroke-width:2"/>';
    var izq=a<=b;
    if(a===b){s+='<text class="cx-txt-f" x="'+(W/2)+'" y="'+(y+32)+'" text-anchor="middle">'+escapar(largo(d.fecha_inicio))+'</text>';}
    else{
      s+='<text class="cx-txt-f" x="'+X(a).toFixed(1)+'" y="'+(y+32)+'" text-anchor="'+(izq?'start':'end')+'">'+escapar(largo(d.fecha_inicio))+'</text>';
      s+='<text class="cx-txt-f" x="'+X(b).toFixed(1)+'" y="'+(y+32)+'" text-anchor="'+(izq?'end':'start')+'">'+escapar(largo(d.fecha_fin))+'</text>';
    }
    $('g-linea').innerHTML=s+'</svg>';
  }
  function pintar(){
    var op=radio('operacion'),e=leerCampos('c-',ids);e.operacion=op;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML='<span style="font-size:.5em">'+escapar(largo(d.fecha_fin))+'</span>';
    $('r-nota').textContent=T('nota_cae',{d:DIAS[d.dia_semana_fin-1]});
    $('r-inicio').textContent=conDia(d.fecha_inicio,d.dia_semana_inicio);
    $('r-dias').textContent=T(d.dias===1?'n_dia':'n_dias',{n:fmt(d.dias,0)});
    $('r-semanas').textContent=T('semanas_dias',{s:fmt(d.semanas,0),d:fmt(d.dias_resto,0)});
    var aj=$('r-ajuste');
    if(d.ajustado){aj.textContent=T('ajuste',{f:largo(d.fecha_tras_meses)});aj.classList.remove('cx-oculto');}else{aj.textContent='';aj.classList.add('cx-oculto');}
    linea(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:conDia(d.fecha_fin,d.dia_semana_fin)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="operacion"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['operacion']);pintar();
})();
