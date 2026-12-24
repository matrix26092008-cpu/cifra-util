(function(){
  var ids=['m','v','h','g'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e12?{notation:'scientific',maximumSignificantDigits:5}:{maximumFractionDigits:a<1?6:2}).format(x);}
  function grafico(d){
    var W=320,H=190,base=H-24,alto=H-60,max=Math.max(d.cinetica,d.potencial);
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'"><line class="cx-eje" x1="20" x2="'+(W-20)+'" y1="'+base+'" y2="'+base+'"/>';
    [['Ec',d.cinetica,'cx-a',60],['Ep',d.potencial,'cx-c',180]].forEach(function(b){
      var a=max>0?alto*b[1]/max:0;
      h+='<rect class="'+b[2]+'" x="'+b[3]+'" y="'+(base-a).toFixed(2)+'" width="80" height="'+a.toFixed(2)+'"/>'
        +'<text class="cx-txt-f" x="'+(b[3]+40)+'" y="'+(base-a-8).toFixed(2)+'" text-anchor="middle">'+escapar(num(b[1])+' J')+'</text>'
        +'<text class="cx-txt" x="'+(b[3]+40)+'" y="'+(base+17)+'" text-anchor="middle">'+b[0]+'</text>';
    });
    $('g-en').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.cinetica)+' J';
    $('r-nota').textContent=T('potencial')+': '+num(d.potencial)+' J';
    $('r-ec').textContent=num(d.cinetica)+' J';$('r-ep').textContent=num(d.potencial)+' J';$('r-suma').textContent=num(d.suma)+' J';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('cinetica')+': '+num(d.cinetica)+' J. '+T('potencial')+': '+num(d.potencial)+' J';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
