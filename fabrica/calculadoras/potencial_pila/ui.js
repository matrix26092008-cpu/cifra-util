(function(){
  var ids=['ec','ea'],voz=null;
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function grafico(ec,ea){
    var W=320,H=132,x0=16,x1=304,lim=Math.max(1,Math.ceil(Math.max(Math.abs(ec),Math.abs(ea))));
    var X=function(v){return x0+(v+lim)/(2*lim)*(x1-x0);};
    function marca(v,y,cl,nombre){var x=X(v),a=x<90?'start':(x>230?'end':'middle');
      return '<line x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="'+y+'" y2="70" stroke="var(--cx-suave)"/><circle class="'+cl+'" cx="'+x.toFixed(1)+'" cy="70" r="7"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="'+(y<70?y-4:y+12)+'" text-anchor="'+a+'">'+escapar(nombre+': '+num(v)+' V')+'</text>';}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<line x1="'+x0+'" x2="'+x1+'" y1="70" y2="70" stroke="var(--cx-suave)" stroke-width="2"/>';
    [-lim,0,lim].forEach(function(v){h+='<line x1="'+X(v)+'" x2="'+X(v)+'" y1="64" y2="76" stroke="var(--cx-suave)"/><text class="cx-txt" x="'+X(v)+'" y="128" text-anchor="middle">'+num(v)+'</text>';});
    h+=marca(ec,30,'cx-a',T('catodo'))+marca(ea,96,'cx-b',T('anodo'))+'</svg>';
    $('g-graf').innerHTML=h;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var txt=num(d.e)+' V',est=T(d.signo>0?'esp':(d.signo<0?'noesp':'equi'));
    $('r-principal').textContent=txt;
    $('r-nota').textContent=est;
    grafico(Number(e.ec),Number(e.ea));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+txt+'. '+est;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
