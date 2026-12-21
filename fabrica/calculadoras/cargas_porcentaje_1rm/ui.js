(function(){
  var ids=['rm','porcentaje','redondeo'],U=CFG.unidades||['kg'],voz=null,unidad=U[0];
  function rangoRm(){var c=conf('rm_'+unidad);var p=$('c-rm'),s=$('s-rm');p.min=c.min;p.max=c.max;s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;}
  if(U.length>1)$('b-unidad').classList.remove('cx-oculto');
  CFG.campos.rm=conf('rm_'+unidad);CFG.campos.redondeo=conf('redondeo_'+unidad);
  var r0=document.querySelector('input[name="unidad"][value="'+U[0]+'"]');if(r0)r0.checked=true;
  iniciarCampo('rm');iniciarCampo('porcentaje');iniciarCampo('redondeo');
  parametrosUrl(ids,['unidad']);
  var rad=document.querySelector('input[name="unidad"]:checked');unidad=(rad&&U.indexOf(rad.value)>=0)?rad.value:U[0];
  var sel=document.querySelector('input[name="unidad"][value="'+unidad+'"]');if(sel)sel.checked=true;
  $('u-rm').textContent=unidad;$('u-redondeo').textContent=unidad;rangoRm();sincronizar('rm');sincronizar('porcentaje');
  function repsTxt(x){return x===null?T('sin_estimacion'):fmt(x,1);}
  function barras(d,p){
    var W=640,fila=26,H=d.tabla.length*fila+8,ml=52,mr=70,max=d.tabla[0].peso,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.tabla.forEach(function(r,k){
      var y=k*fila+4,w=max>0?(W-ml-mr)*r.peso/max:0;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+14)+'" text-anchor="end">'+r.pct+' %</text><rect class="'+(r.pct===p?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+14)+'">'+fmt(r.peso,1)+'</text>';
    });
    $('g-pct').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var p=Number(e.porcentaje);
    $('r-etq').textContent=T('res_peso',{p:p});
    $('r-peso').innerHTML=fmt(d.peso,1)+'<small>'+unidad+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-reps').textContent=repsTxt(d.reps);
    $('r-rango').textContent=d.reps===null?T('sin_estimacion'):(d.reps_epley===d.reps_brzycki?fmt(d.reps,0):fmt(Math.min(d.reps_epley,d.reps_brzycki),1)+' – '+fmt(Math.max(d.reps_epley,d.reps_brzycki),1));
    barras(d,p);
    $('th-peso').textContent=T('th_peso')+' ('+unidad+')';
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.pct+' %</td><td class="n">'+fmt(r.peso,1)+'</td><td class="n">'+(r.reps===null?'—':fmt(r.reps,1))+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:p,m:fmt(d.peso,1)+' '+unidad});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===unidad)return;var v=parseFloat($('c-rm').value),f=(unidad==='kg'&&nueva==='lb')?2.2046226218:(unidad==='lb'&&nueva==='kg')?1/2.2046226218:1;
    unidad=nueva;CFG.campos.rm=conf('rm_'+unidad);rangoRm();$('u-rm').textContent=unidad;$('u-redondeo').textContent=unidad;
    $('c-redondeo').value=conf('redondeo_'+unidad).valor;
    if(isFinite(v)){$('c-rm').value=Math.round(v*f*10)/10;sincronizar('rm');}
    pintar();});});
  iniciarCopiar(ids,['unidad']);pintar();
})();
