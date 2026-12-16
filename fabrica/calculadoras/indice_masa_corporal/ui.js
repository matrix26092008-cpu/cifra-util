(function(){
  var ids=['peso','altura','edad'],voz=null,NOM=['bajo','normal','sobrepeso','obesidad'];
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function barra(d){
    var W=640,H=92,ml=14,mr=14,mn=14,mx=44,X=function(v){return ml+(W-ml-mr)*(Math.max(mn,Math.min(mx,v))-mn)/(mx-mn);};
    var lim=[mn,18.5,25,30,mx],h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var i=0;i<4;i++){
      var x0=X(lim[i]),x1=X(lim[i+1]);
      h+='<rect class="'+(i===d.categoria?'cx-a':'cx-b')+'" x="'+x0.toFixed(1)+'" y="30" width="'+Math.max(0,x1-x0-2).toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+((x0+x1)/2-1).toFixed(1)+'" y="72" text-anchor="middle">'+escapar(T('cat_'+NOM[i]))+'</text>';
    }
    [18.5,25,30].forEach(function(v){h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="86" text-anchor="middle">'+fmt(v,v===18.5?1:0)+'</text>';});
    var mx2=X(d.imc);
    h+='<path class="cx-c" d="M'+(mx2-6).toFixed(1)+' 4 L'+(mx2+6).toFixed(1)+' 4 L'+mx2.toFixed(1)+' 16 Z"/><line class="cx-eje" x1="'+mx2.toFixed(1)+'" x2="'+mx2.toFixed(1)+'" y1="16" y2="54" style="stroke:currentColor"/>';
    $('g-imc').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var c=T('cat_'+NOM[d.categoria]);
    $('r-imc').innerHTML=fmt(d.imc,1)+'<small>kg/m²</small>';
    $('r-nota').textContent=c;
    $('r-rango').textContent=fmt(d.peso_min,1)+' – '+fmt(d.peso_max,1)+' kg';
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.imc,1),c:c});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
