(function(){
  var ids=['m','ang','mus','muk','g','l'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);if(a<1e-9)x=0;return _formato(a>=1e9||(a>=1e-9&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function grafico(d,ang){
    var W=320,H=210,r=ang*Math.PI/180,x0=20,y0=172,base=Math.min(270,r>0?130/Math.tan(r):270),alto=base*Math.tan(r);
    var ox=x0+(270-base)/2,ux=Math.cos(r),uy=-Math.sin(r),nx=-Math.sin(r),ny=-Math.cos(r);
    var largo=base/Math.cos(r),s=largo*0.55,cx=ox+ux*s+nx*14,cy=y0+uy*s+ny*14;
    function p(a,b){return (cx+ux*a+nx*b).toFixed(1)+','+(cy+uy*a+ny*b).toFixed(1);}
    var F=55/d.peso;
    function flecha(dx,dy,etq,fin,sube){
      var x=cx+dx,y=cy+dy,l=Math.sqrt(dx*dx+dy*dy);if(l<3)return '';
      var ex=dx/l,ey=dy/l;
      return '<line stroke="var(--cx-acento)" stroke-width="2.2" x1="'+cx.toFixed(1)+'" y1="'+cy.toFixed(1)+'" x2="'+x.toFixed(1)+'" y2="'+y.toFixed(1)+'"/>'
        +'<polygon class="cx-a" points="'+x.toFixed(1)+','+y.toFixed(1)+' '+(x-7*ex-4*ey).toFixed(1)+','+(y-7*ey+4*ex).toFixed(1)+' '+(x-7*ex+4*ey).toFixed(1)+','+(y-7*ey-4*ex).toFixed(1)+'"/>'
        +'<text class="cx-txt-f" x="'+(x+6*ex).toFixed(1)+'" y="'+(y+6*ey+4-(sube||0)).toFixed(1)+'" text-anchor="'+fin+'">'+etq+'</text>';
    }
    $('g-pi').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<polygon fill="none" stroke="var(--cx-suave)" stroke-width="1.5" points="'+ox+','+y0+' '+(ox+base)+','+y0+' '+(ox+base)+','+(y0-alto).toFixed(1)+'"/>'
      +'<polygon fill="none" stroke="var(--cx-suave)" stroke-width="1.8" points="'+p(-18,-14)+' '+p(18,-14)+' '+p(18,14)+' '+p(-18,14)+'"/>'
      +flecha(0,d.peso*F,'P','start')
      +flecha(nx*d.normal*F,ny*d.normal*F,'N','end')
      +flecha(ux*d.rozamiento*F,uy*d.rozamiento*F,'F<tspan dy="3" font-size="9">r</tspan>','start',10)
      +'<text class="cx-txt" x="'+(ox+34)+'" y="'+(y0+16)+'">θ = '+escapar(num(ang))+'°</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var txt=num(d.resultado)+' m/s²';
    $('r-principal').textContent=txt;
    $('r-nota').textContent=d.quieto?T('quieto'):T('desliza');
    $('r-peso').textContent=num(d.peso)+' N';
    $('r-px').textContent=num(d.px)+' N';
    $('r-normal').textContent=num(d.normal)+' N';
    $('r-max').textContent=num(d.roz_max)+' N';
    $('r-roz').textContent=num(d.rozamiento)+' N';
    $('r-lim').textContent=num(d.angulo_limite)+'°';
    $('l-t').classList.toggle('cx-oculto',d.quieto);
    $('l-v').classList.toggle('cx-oculto',d.quieto);
    $('r-tiempo').textContent=d.quieto?'':num(d.tiempo)+' s';
    $('r-vel').textContent=d.quieto?'':num(d.velocidad)+' m/s';
    grafico(d,Number(e.ang));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+txt;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
