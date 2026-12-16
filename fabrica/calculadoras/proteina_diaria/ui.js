(function(){
  var ids=['peso_kg'],todos=['peso_kg','situacion'],voz=null,SIT=['ninguna','embarazo_1','embarazo_2','embarazo_3','lactancia_0_6','lactancia_6_mas'];
  var sel=$('c-situacion');
  sel.innerHTML=SIT.map(function(s){return '<option value="'+s+'">'+escapar(T('s_'+s))+'</option>';}).join('');
  ids.forEach(iniciarCampo);parametrosUrl(todos);ids.forEach(sincronizar);
  if(!sel.value)sel.value='ninguna';
  function barras(p,actual){
    var W=640,fila=30,H=SIT.length*fila+8,ml=210,mr=70,v=SIT.map(function(s){return detalle({peso_kg:p,situacion:s}).pri_g;}),mx=Math.max.apply(null,v),h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    SIT.forEach(function(s,k){
      var y=k*fila+4,w=(W-ml-mr)*v[k]/mx,nom=T('s_'+s);if(nom.length>30)nom=nom.slice(0,29)+'…';
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+escapar(nom)+'</text><rect class="'+(s===actual?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+15)+'">'+fmt(v[k],0)+' g</text>';
    });
    $('g-prot').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',todos),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-pri').innerHTML=fmt(d.pri_g,0)+'<small>g/'+T('dia')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-ar').textContent=fmt(d.ar_g,0)+' g/'+T('dia');
    $('r-kg').textContent=fmt(d.pri_g_kg,2)+' g/kg';
    barras(Number(e.peso_kg),e.situacion);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.pri_g,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  sel.addEventListener('change',pintar);
  iniciarCopiar(todos);pintar();
})();
