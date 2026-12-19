(function(){
  var ids=['peso_corporal','anio_nacimiento','anio_competicion'],RAD=['sexo'],voz=null,L={hombre:[59,66,74,83,93,105,120],mujer:[47,52,57,63,69,76,84]},EX={hombre:53,mujer:43};
  ids.forEach(iniciarCampo);parametrosUrl(ids,RAD);ids.forEach(sincronizar);
  function rad(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function clases(d,sexo,w){
    var lims=L[sexo].slice();if(d.categoria_edad==='subjunior'||d.categoria_edad==='junior')lims.unshift(EX[sexo]);
    var n=lims.length+1,W=640,fila=26,H=n*fila+8,ml=64,mr=20,mx=lims[lims.length-1]*1.15,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var i=0;i<n;i++){
      var lo=i===0?0:lims[i-1],hi=i<lims.length?lims[i]:mx,y=i*fila+4,x0=ml+(W-ml-mr)*lo/mx,x1=ml+(W-ml-mr)*hi/mx,act=(i<lims.length)?(d.clase===lims[i]&&!d.mas):d.mas;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+14)+'" text-anchor="end">'+(i<lims.length?lims[i]:lims[lims.length-1]+'+')+'</text><rect class="'+(act?'cx-a':'cx-b')+'" x="'+x0.toFixed(1)+'" y="'+y+'" width="'+Math.max(2,x1-x0-2).toFixed(1)+'" height="18" rx="3"/>';
    }
    var mxp=ml+(W-ml-mr)*Math.min(w,mx)/mx;
    h+='<line class="cx-eje" style="stroke:currentColor" x1="'+mxp.toFixed(1)+'" x2="'+mxp.toFixed(1)+'" y1="0" y2="'+H+'"/>';
    $('g-clases').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.sexo=rad('sexo');var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-clase').innerHTML=fmt(d.clase,0)+(d.mas?'+':'')+'<small>kg</small>';
    $('r-nota').textContent=T('cat_'+d.categoria_edad)+(d.tambien_open?' · '+T('tambien_open'):'');
    $('r-edad').textContent=d.edad+' '+T('uni_anios');
    $('r-margen').textContent=d.margen===null?T('sin_limite'):fmt(d.margen,2)+' kg';
    $('r-bajar').textContent=d.bajar_para_inferior===null?T('no_hay'):fmt(d.bajar_para_inferior,2)+' kg';
    clases(d,e.sexo,+e.peso_corporal);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{c:fmt(d.clase,0)+(d.mas?'+':''),e:T('cat_'+d.categoria_edad)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,RAD);pintar();
})();
