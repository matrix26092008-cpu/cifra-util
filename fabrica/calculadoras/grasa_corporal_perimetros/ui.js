(function(){
  var largos=['altura','cuello','abdomen','cadera'],ids=largos.concat(['edad']),voz=null,cm=CFG.cm_por_unidad||1;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['sexo']);ids.forEach(sincronizar);
  function sexo(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'';}
  function barra(a,b,na,nb){
    var W=640,H=84,ml=2,an=W-4,t=a+b,xa=an*a/t;
    $('g-comp').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<rect class="cx-a" x="'+ml+'" y="8" width="'+Math.max(0,xa-2).toFixed(1)+'" height="34" rx="3"/>'
      +'<rect class="cx-b" x="'+(ml+xa).toFixed(1)+'" y="8" width="'+Math.max(0,an-xa).toFixed(1)+'" height="34" rx="3"/>'
      +'<text class="cx-txt-f" x="'+ml+'" y="66">'+escapar(na)+'</text><text class="cx-txt-f" x="'+(W-2)+'" y="66" text-anchor="end">'+escapar(nb)+'</text></svg>';
  }
  function pintar(){
    var s=sexo(),e=leerCampos('c-',ids);
    $('w-cadera').classList.toggle('cx-oculto',s!=='mujer');
    $('h-abdomen').textContent=T(s==='mujer'?'ayuda_abdomen_mujer':'ayuda_abdomen');
    largos.forEach(function(k){if(e[k]!=='')e[k]=Number(e[k])*cm;});
    e.sexo=s;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var g=fmt(d.grasa,1);
    $('r-cifra').textContent=pct(d.grasa,1);
    $('r-dens').textContent=fmt(d.densidad,4)+' g/ml';
    $('r-resto').textContent=pct(d.resto,1);
    barra(d.grasa,d.resto,T('leyenda_grasa')+' '+pct(d.grasa,1),T('leyenda_resto')+' '+pct(d.resto,1));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{g:g});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['sexo']);pintar();
})();
