(function(){
  var ids=['peso','repeticiones'],U=CFG.unidades||['kg'],voz=null,unidad=U[0];
  function rangoPeso(){var c=conf('peso_'+unidad);var p=$('c-peso'),s=$('s-peso');p.min=c.min;p.max=c.max;s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;}
  if(U.length>1)$('b-unidad').classList.remove('cx-oculto');
  var c0=conf('peso_'+unidad);CFG.campos.peso=c0;
  var r0=document.querySelector('input[name="unidad"][value="'+U[0]+'"]');if(r0)r0.checked=true;
  iniciarCampo('peso');iniciarCampo('repeticiones');
  parametrosUrl(ids,['unidad']);
  var rad=document.querySelector('input[name="unidad"]:checked');unidad=(rad&&U.indexOf(rad.value)>=0)?rad.value:U[0];
  var sel=document.querySelector('input[name="unidad"][value="'+unidad+'"]');if(sel)sel.checked=true;
  $('u-peso').textContent=unidad;rangoPeso();sincronizar('peso');sincronizar('repeticiones');
  function peso(kg){return kg;}
  function barras(d){
    var W=640,fila=26,H=d.tabla.length*fila+8,ml=52,mr=70,max=d.tabla[0].peso,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.tabla.forEach(function(r,k){
      var y=k*fila+4,w=(W-ml-mr)*r.peso/max;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+14)+'" text-anchor="end">'+r.pct+' %</text><rect class="'+(k===0?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+14)+'">'+fmt(r.peso,1)+'</text>';
    });
    $('g-pct').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-media').innerHTML=fmt(d.media,1)+'<small>'+unidad+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-epley').textContent=fmt(d.epley,1)+' '+unidad;$('r-brzycki').textContent=fmt(d.brzycki,1)+' '+unidad;
    barras(d);
    $('th-peso').textContent=T('th_peso')+' ('+unidad+')';
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+r.pct+' %</td><td class="n">'+fmt(r.peso,1)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.media,1)+' '+unidad});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===unidad)return;var v=parseFloat($('c-peso').value),f=(unidad==='kg'&&nueva==='lb')?2.2046226218:(unidad==='lb'&&nueva==='kg')?1/2.2046226218:1;
    unidad=nueva;CFG.campos.peso=conf('peso_'+unidad);rangoPeso();$('u-peso').textContent=unidad;
    if(isFinite(v)){$('c-peso').value=Math.round(v*f*10)/10;sincronizar('peso');}
    pintar();});});
  iniciarCopiar(ids,['unidad']);pintar();
})();
