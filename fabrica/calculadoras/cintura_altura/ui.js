(function(){
  var ids=['cintura','altura','edad'],voz=null,NOM=['bajo','saludable','aumentada','alta'];
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function barra(d){
    var W=640,H=92,ml=14,mr=14,mn=0.3,mx=0.8,X=function(v){return ml+(W-ml-mr)*(Math.max(mn,Math.min(mx,v))-mn)/(mx-mn);};
    var lim=[mn,0.4,0.5,0.6,mx],h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var i=0;i<4;i++){
      var x0=X(lim[i]),x1=X(lim[i+1]);
      h+='<rect class="'+(i===d.categoria?'cx-a':'cx-b')+'" x="'+x0.toFixed(1)+'" y="30" width="'+Math.max(0,x1-x0-2).toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+((x0+x1)/2-1).toFixed(1)+'" y="72" text-anchor="middle">'+escapar(T('cat_'+NOM[i]))+'</text>';
    }
    [0.4,0.5,0.6].forEach(function(v){h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="86" text-anchor="middle">'+fmt(v,1)+'</text>';});
    var m=X(d.ratio);
    h+='<path class="cx-c" d="M'+(m-6).toFixed(1)+' 4 L'+(m+6).toFixed(1)+' 4 L'+m.toFixed(1)+' 16 Z"/><line class="cx-eje" x1="'+m.toFixed(1)+'" x2="'+m.toFixed(1)+'" y1="16" y2="54" style="stroke:currentColor"/>';
    $('g-ratio').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var c=T('cat_'+NOM[d.categoria]);
    $('r-ratio').innerHTML=fmt(d.ratio,2);
    $('r-nota').textContent=c;
    $('r-mitad').textContent=fmt(d.mitad_altura,1)+' cm';
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.ratio,2),c:c});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
