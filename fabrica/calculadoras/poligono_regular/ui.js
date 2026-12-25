(function(){
  var ids=['n','lado'],voz=null;
  iniciarCampo('n');iniciarCampo('lado');
  parametrosUrl(ids);sincronizar('n');sincronizar('lado');
  function nf(x){return _formato({maximumSignificantDigits:7}).format(x);}
  /* Dibujo a tamaño fijo: centro, radios a dos vértices consecutivos y apotema */
  function dibujo(n){
    var W=640,H=240,cx=W/2,cy=H/2,R=105,p=[],i,a0=Math.PI/2+Math.PI/n;
    for(i=0;i<n;i++){var t=a0+2*Math.PI*i/n;p.push([cx+R*Math.cos(t),cy+R*Math.sin(t)]);}
    function c(q){return q[0].toFixed(2)+' '+q[1].toFixed(2);}
    var a=p[n-1],b=p[0],mx=(a[0]+b[0])/2,my=(a[1]+b[1])/2;
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    s+='<path class="cx-a" d="M'+cx+' '+cy+' L'+c(a)+' L'+c(b)+' Z"/>';
    s+='<path fill="none" stroke="var(--cx-suave)" stroke-width="1.5" d="M'+p.map(c).join(' L')+' Z"/>';
    s+='<line class="cx-eje" x1="'+cx+'" y1="'+cy+'" x2="'+mx.toFixed(2)+'" y2="'+my.toFixed(2)+'"/>';
    $('g-fig').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var u=' '+T('uni');
    $('r-principal').textContent=nf(d.interior)+'°';
    $('r-nota').textContent=T('nota',{n:nf(+e.n),l:nf(+e.lado)});
    $('r-exterior').textContent=nf(d.exterior)+'°';
    $('r-central').textContent=nf(d.central)+'°';
    $('r-suma').textContent=nf(d.suma)+'°';
    $('r-perimetro').textContent=nf(d.perimetro)+u;
    $('r-apotema').textContent=nf(d.apotema)+u;
    $('r-radio').textContent=nf(d.radio)+u;
    $('r-area').textContent=nf(d.area)+' '+T('uni_cuad');
    dibujo(+e.n);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:nf(d.interior),a:nf(d.area)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
