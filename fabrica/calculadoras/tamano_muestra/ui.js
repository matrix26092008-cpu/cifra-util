(function(){
  var ids=['confianza','p','ep','sigma','em','N'],voz=null;
  parametrosUrl(ids,['tipo']);ids.forEach(iniciarCampo);
  function radio(){var r=document.querySelector('input[name="tipo"]:checked');return r?r.value:'proporcion';}
  function num(x){return _formato({maximumFractionDigits:2}).format(x);}
  /* Barras: tamaño necesario con la mitad, una vez y media y el doble del margen elegido */
  function grafico(e){
    var campo=e.tipo==='media'?'em':'ep',base=+e[campo],l=[],m=0;
    [0.5,1,1.5,2].forEach(function(f){var x={},k;for(k in e)x[k]=e[k];x[campo]=base*f;var d=detalle(x);if(!d.error){l.push({e:base*f,n:d.n,sel:f===1});m=Math.max(m,d.n);}});
    var W=320,H=190,p0=22,paso=(W-2*p0)/Math.max(1,l.length),h;
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><line class="cx-eje" x1="'+p0+'" x2="'+(W-p0)+'" y1="'+(H-30)+'" y2="'+(H-30)+'"/>';
    l.forEach(function(b,i){
      var alto=(H-60)*b.n/m,x=p0+i*paso;
      h+='<rect class="'+(b.sel?'cx-a':'cx-b')+'" x="'+(x+paso*0.18).toFixed(1)+'" y="'+(H-30-alto).toFixed(1)+'" width="'+(paso*0.64).toFixed(1)+'" height="'+alto.toFixed(1)+'"/>';
      h+='<text class="cx-txt-f" x="'+(x+paso/2).toFixed(1)+'" y="'+(H-36-alto).toFixed(1)+'" text-anchor="middle">'+escapar(corto(b.n))+'</text>';
      h+='<text class="cx-txt" x="'+(x+paso/2).toFixed(1)+'" y="'+(H-12)+'" text-anchor="middle">±'+escapar(num(b.e))+(e.tipo==='media'?'':' %')+'</text>';
    });
    $('g-tm').innerHTML=h+'</svg>';
  }
  function pintar(){
    var tipo=radio(),med=tipo==='media';
    ['p','ep'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',med);});
    ['sigma','em'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',!med);});
    var e=leerCampos('c-',ids);e.tipo=tipo;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=fmt(d.n);
    $('r-nota').textContent=T(e.N===''?'nota_inf':'nota_fin',{c:num(+e.confianza),m:num(+e[med?'em':'ep'])+(med?'':' %'),N:e.N===''?'':fmt(+e.N)});
    $('r-inf').textContent=fmt(d.n_infinita);$('r-exacto').textContent=num(d.exacto);
    $('r-z').textContent=_formato({maximumFractionDigits:4}).format(d.z);
    grafico(e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-nota').textContent+' '+$('r-principal').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo']);pintar();
})();
