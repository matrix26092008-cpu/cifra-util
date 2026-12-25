(function(){
  var vals=['v1','v2','v3','v4','v5','v6'],ids=['total','n'].concat(vals),voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);sincronizar('total');sincronizar('n');
  function nf(x){return _formato({maximumFractionDigits:x!==0&&Math.abs(x)<0.01?8:2}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'directo';}
  function dibujo(partes){
    var W=640,h=30,H=partes.length*h+4,max=Math.max.apply(null,partes);
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    partes.forEach(function(p,i){var w=Math.max(1,p/max*440),y=i*h+4;
      s+='<text class="cx-txt-f" x="34" y="'+(y+16)+'" text-anchor="end">'+(i+1)+'</text><rect class="cx-a" x="44" y="'+y+'" width="'+w.toFixed(1)+'" height="22"/><text class="cx-txt-f" x="'+(52+w).toFixed(1)+'" y="'+(y+16)+'">'+nf(p)+'</text>';});
    $('g-fig').innerHTML=s+'</svg>';
  }
  function pintar(){
    var n=Number($('c-n').value),ok=n>=2&&n<=6&&n===Math.floor(n),i;
    for(i=1;i<=6;i++)$('f-v'+i).classList.toggle('cx-oculto',ok&&i>n);
    if(!ok){mostrarError('n');return;}
    var e={modo:modo(),total:$('c-total').value,valores:vals.slice(0,n).map(function(k){return $('c-'+k).value;})};
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var partes=[],li='';
    for(i=1;i<=n;i++){partes.push(d['parte'+i]);li+='<li><span>'+escapar(T('parte',{i:i,v:nf(+e.valores[i-1])}))+'</span><b>'+nf(d['parte'+i])+'</b></li>';}
    li+='<li><span>'+escapar(T('res_constante'))+'</span><b>'+nf(d.constante)+'</b></li>';
    $('r-principal').textContent=nf(d.parte1);
    $('r-nota').textContent=T('nota_'+e.modo,{t:nf(+e.total),n:n});
    $('r-partes').innerHTML=li;
    dibujo(partes);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:nf(d.parte1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
