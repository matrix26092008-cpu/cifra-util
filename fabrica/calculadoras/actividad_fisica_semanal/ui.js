(function(){
  var ids=['moderado','vigoroso','fuerza'],voz=null,alto=I18N.t.tramo_alto!=='no';
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function barra(d){
    var W=640,H=92,ml=14,mr=14,mx=450,X=function(v){return ml+(W-ml-mr)*Math.min(mx,v)/mx;};
    var marcas=alto?[150,300]:[150],lim=[0].concat(marcas,[mx]),h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var cat=alto?d.categoria:Math.min(1,d.categoria);
    for(var i=0;i<lim.length-1;i++){
      var x0=X(lim[i]),x1=X(lim[i+1]);
      h+='<rect class="'+(i===cat?'cx-a':'cx-b')+'" x="'+x0.toFixed(1)+'" y="30" width="'+(x1-x0-2).toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+((x0+x1)/2).toFixed(1)+'" y="72" text-anchor="middle">'+escapar(T('cat_'+i))+'</text>';
    }
    marcas.forEach(function(v){h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="88" text-anchor="middle">'+fmt(v)+'</text>';});
    var m=X(d.equivalentes);
    h+='<path class="cx-c" d="M'+(m-6).toFixed(1)+' 4 L'+(m+6).toFixed(1)+' 4 L'+m.toFixed(1)+' 16 Z"/><line class="cx-eje" x1="'+m.toFixed(1)+'" x2="'+m.toFixed(1)+'" y1="16" y2="54" style="stroke:currentColor"/>';
    $('g-act').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var n=T(d.categoria===0?'nota_0':(d.categoria===2&&alto?'nota_2':'nota_1'));
    $('r-cifra').textContent=fmt(d.equivalentes)+' min';
    $('r-nota').textContent=n;
    $('r-pct').textContent=fmt(d.porcentaje)+' %';
    $('r-faltan').textContent=fmt(d.faltan)+' min';
    $('r-fuerza').textContent=T(d.cumple_fuerza?'si':'no');
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.equivalentes),c:n});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
