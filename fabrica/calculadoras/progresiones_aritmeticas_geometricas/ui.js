(function(){
  var ids=['a1','p','n'],voz=null;
  parametrosUrl(ids,['tipo']);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function tipo(){var x=document.querySelector('input[name="tipo"]:checked');return x?x.value:'arit';}
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function grafico(t){
    var W=320,H=200,p=12,hi=Math.max.apply(null,t.concat([0])),lo=Math.min.apply(null,t.concat([0])),r=(hi-lo)||1,hueco=(W-2*p)/t.length;
    function Y(v){return p+(hi-v)/r*(H-2*p-14);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    t.forEach(function(v,i){
      var x=p+i*hueco;
      h+='<rect class="cx-a" x="'+(x+hueco*0.15).toFixed(1)+'" y="'+Math.min(Y(v),Y(0)).toFixed(1)+'" width="'+(hueco*0.7).toFixed(1)+'" height="'+Math.abs(Y(v)-Y(0)).toFixed(1)+'"/>';
      h+='<text class="cx-txt" x="'+(x+hueco/2).toFixed(1)+'" y="'+(H-4)+'" text-anchor="middle">'+(i+1)+'</text>';
    });
    h+='<line class="cx-eje" x1="'+p+'" x2="'+(W-p)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    $('g-pr').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.tipo=tipo();
    $('e-p').textContent=T(e.tipo==='arit'?'d':'r');
    var s=$('s-p');if(s)s.setAttribute('aria-label',$('e-p').textContent);
    $('r-formula').textContent=T(e.tipo==='arit'?'formula_arit':'formula_geom');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var v={n:n(d.n),an:n(d.resultado),s:n(d.suma)};
    $('r-principal').textContent=v.an;
    $('r-nota').textContent=T('nota_an',v);
    $('r-suma').textContent=v.s;
    $('r-primeros').textContent=d.primeros.map(n).join(' · ')+(d.n>10?' · …':'');
    grafico(d.primeros);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',v);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo']);pintar();
})();
