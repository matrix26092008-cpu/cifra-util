(function(){
  var ids=['m','cuerpo'],voz=null;
  iniciarCampo('m');
  parametrosUrl(ids);
  if(!GRAVEDAD[$('c-cuerpo').value])$('c-cuerpo').value='luna';
  sincronizar('m');
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||a<1e-4?{notation:'scientific',maximumSignificantDigits:4}:{maximumFractionDigits:a<1?4:2}).format(x);}
  function grafico(d,c){
    var cuerpos=Object.keys(GRAVEDAD),W=320,fila=22,H=cuerpos.length*fila+6,x0=92,ancho=150,max=0;
    cuerpos.forEach(function(k){max=Math.max(max,GRAVEDAD[k]);});
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    cuerpos.forEach(function(k,i){
      var y=i*fila+4,w=GRAVEDAD[k]/max*ancho,sel=k===c;
      s+='<text class="'+(sel?'cx-txt-f':'cx-txt')+'" x="'+(x0-6)+'" y="'+(y+12)+'" text-anchor="end">'+escapar(T('b_'+k))+'</text>'
        +'<rect x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="15" rx="2" '+(sel?'class="cx-a"':'fill="none" stroke="var(--cx-suave)"')+'/>'
        +'<text class="'+(sel?'cx-txt-f':'cx-txt')+'" x="'+(x0+w+6).toFixed(1)+'" y="'+(y+12)+'">'+escapar(num(d.m*GRAVEDAD[k])+' N')+'</text>';
    });
    $('g-cal').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var et=T('p')+' · '+T('b_'+e.cuerpo);
    $('r-etq').textContent=et;
    $('r-principal').textContent=num(d.p)+' N';
    $('r-nota').textContent=T('masa_igual',{m:num(d.m)});
    $('r-g').textContent=num(d.g)+' m/s²';
    $('r-pt').textContent=num(d.p_tierra)+' N';
    $('r-prop').textContent=num(d.proporcion);
    $('r-bal').textContent=num(d.kg_balanza)+' kg';
    grafico(d,e.cuerpo);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=et+': '+num(d.p)+' N';},700);
  }
  ligarCampo('m',pintar);escuchar('c-',['cuerpo'],pintar);
  iniciarCopiar(ids);pintar();
})();
