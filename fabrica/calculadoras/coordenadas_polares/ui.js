(function(){
  var ids=['x','y','r','a'],radios=['modo','unidad'],voz=null;
  parametrosUrl(ids,radios);ids.forEach(iniciarCampo);
  function elegido(n){return document.querySelector('input[name="'+n+'"]:checked').value;}
  function n(v){var a=Math.abs(v);if(a<1e-12)v=0;return (a!==0&&(a>=1e12||a<1e-4)&&a>=1e-12)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumSignificantDigits:6}).format(v);}
  function grafico(d){
    var S=300,c=150,R=112,m=Math.max(Math.abs(d.x),Math.abs(d.y))||1;
    var X=c+d.x/m*R,Y=c-d.y/m*R,q=34;
    var h='<svg viewBox="0 0 '+S+' '+S+'" style="max-width:360px" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<line class="cx-eje" x1="10" x2="290" y1="'+c+'" y2="'+c+'"/><line class="cx-eje" x1="'+c+'" x2="'+c+'" y1="10" y2="290"/>'
      +'<text class="cx-txt" x="290" y="'+(c-6)+'" text-anchor="end">x</text><text class="cx-txt" x="'+(c+6)+'" y="18">y</text>';
    if(!d.origen){
      h+='<path fill="none" stroke="var(--cx-suave)" stroke-dasharray="4 3" d="M'+X.toFixed(1)+' '+c+'V'+Y.toFixed(1)+'H'+c+'"/>';
      var t=Math.atan2(d.y,d.x);if(t<0)t+=2*Math.PI;
      if(t>1e-9)h+='<path fill="none" stroke="var(--cx-suave)" stroke-width="1.5" d="M'+(c+q)+' '+c+'A'+q+' '+q+' 0 '+(t>Math.PI?1:0)+' 0 '+(c+q*Math.cos(t)).toFixed(1)+' '+(c-q*Math.sin(t)).toFixed(1)+'"/>';
      h+='<text class="cx-txt" x="'+(c+(q+13)*Math.cos(t/2)).toFixed(1)+'" y="'+(c-(q+13)*Math.sin(t/2)+4).toFixed(1)+'" text-anchor="middle">'+escapar(T('simbolo'))+'</text>'
        +'<line x1="'+c+'" y1="'+c+'" x2="'+X.toFixed(1)+'" y2="'+Y.toFixed(1)+'" style="stroke:var(--cx-acento);stroke-width:2.5"/>'
        +'<text class="cx-txt" x="'+((c+X)/2+(d.x*d.y>0?-8:8)).toFixed(1)+'" y="'+((c+Y)/2-6).toFixed(1)+'" text-anchor="middle">r</text>';
    }
    h+='<circle cx="'+X.toFixed(1)+'" cy="'+Y.toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>';
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var m=elegido('modo'),u=elegido('unidad'),polar=m==='polar';
    ['x','y'].forEach(function(k){$('bl-'+k).classList.toggle('cx-oculto',!polar);});
    ['r','a'].forEach(function(k){$('bl-'+k).classList.toggle('cx-oculto',polar);});
    var e=leerCampos('c-',ids);e.modo=m;e.unidad=u;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var g=n(d.grados)+'°',rad=n(d.radianes)+' rad';
    var ang=d.origen&&polar?T('sin_angulo'):(u==='grados'?g:rad);
    var principal=polar?'r = '+n(d.r)+' ; '+T('simbolo')+' = '+ang:'x = '+n(d.x)+' ; y = '+n(d.y);
    $('r-principal').textContent=principal;
    $('r-nota').textContent=d.origen?T('nota_origen'):T(polar?'nota_polar':'nota_cart');
    $('r-cart').textContent='('+n(d.x)+' ; '+n(d.y)+')';
    $('r-r').textContent=n(d.r);
    var vacio=d.origen&&polar;
    $('r-g').textContent=vacio?T('sin_angulo'):g;
    $('r-rad').textContent=vacio?T('sin_angulo'):rad+' ≈ '+n(d.radianes/Math.PI)+' π';
    $('r-360').textContent=vacio?T('sin_angulo'):n(d.grados_360)+'°';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=principal;},700);
  }
  escuchar('c-',ids,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  /* Al cambiar de unidad se convierte el ángulo escrito para que siga siendo el mismo */
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    var el=$('c-a'),v=parseFloat(el.value);
    if(isFinite(v))el.value=String(+(r.value==='rad'?v*Math.PI/180:v*180/Math.PI).toFixed(8));
    pintar();
  });});
  iniciarCopiar(ids,radios);pintar();
})();
