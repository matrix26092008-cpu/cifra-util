(function(){
  var voz=null;
  parametrosUrl(['z','a','q']);
  function grafico(v){
    var W=320,fila=26,max=Math.max(v[0][1],v[1][1],v[2][1],1),h='<svg viewBox="0 0 '+W+' '+(3*fila+6)+'" role="img" aria-label="'+escapar(v.map(function(x){return x[0]+': '+x[1];}).join(', '))+'">';
    v.forEach(function(x,i){
      var y=i*fila+4,a=Math.max(1,160*x[1]/max);
      h+='<text class="cx-txt-f" x="100" y="'+(y+14)+'" text-anchor="end">'+escapar(x[0])+'</text>'
        +'<rect class="'+['cx-a','cx-b','cx-c'][i]+'" x="108" y="'+y+'" width="'+a.toFixed(1)+'" height="18"/>'
        +'<text class="cx-txt" x="'+(114+a).toFixed(1)+'" y="'+(y+14)+'">'+fmt(x[1])+'</text>';
    });
    $('g-part').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',['z','a','q']));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var c=d.carga,m=Math.abs(c),carga=c?(m>1?m:'')+(c>0?'+':'−'):'';
    $('r-principal').innerHTML='<span style="display:inline-block;vertical-align:middle;text-align:right;font-size:.55em;line-height:1.15;margin-right:.1em">'+d.masico+'<br>'+d.protones+'</span><span style="vertical-align:middle">'+escapar(d.simbolo||'?')+(carga?'<sup style="font-size:.55em">'+carga+'</sup>':'')+'</span>';
    $('r-nota').textContent=T(c>0?'cation':(c<0?'anion':'neutro'));
    $('r-p').textContent=fmt(d.protones);$('r-n').textContent=fmt(d.neutrones);$('r-e').textContent=fmt(d.electrones);
    grafico([[T('protones'),d.protones],[T('neutrones'),d.neutrones],[T('electrones'),d.electrones]]);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('protones')+': '+d.protones+'. '+T('neutrones')+': '+d.neutrones+'. '+T('electrones')+': '+d.electrones+'.';},700);
  }
  escuchar('c-',['z','a','q'],pintar);
  iniciarCopiar(['z','a','q']);pintar();
})();
