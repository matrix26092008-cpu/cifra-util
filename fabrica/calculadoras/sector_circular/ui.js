(function(){
  var ids=['radio','angulo'],voz=null;
  function unidad(){var r=document.querySelector('input[name="unidad"]:checked');return r?r.value:'grados';}
  iniciarCampo('radio');iniciarCampo('angulo');
  parametrosUrl(ids,['unidad']);
  function nf(x){return _formato({maximumSignificantDigits:7}).format(x);}
  function ajustar(){
    var rad=unidad()==='rad',n=$('c-angulo'),s=$('s-angulo'),c=conf('angulo');
    n.max=rad?2*Math.PI:c.max;s.min=rad?0.01:c.rmin;s.max=rad?6.28:c.rmax;s.step=rad?0.01:c.paso_rango;
    $('u-angulo').textContent=rad?'rad':'°';sincronizar('radio');sincronizar('angulo');
  }
  ajustar();
  function dibujo(d){
    var W=640,H=220,cx=W/2,cy=H/2,R=95,t=Math.min(d.rad,2*Math.PI);
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'"><circle class="cx-eje" fill="none" cx="'+cx+'" cy="'+cy+'" r="'+R+'"/>';
    if(t>=2*Math.PI-1e-9)s+='<circle class="cx-a" cx="'+cx+'" cy="'+cy+'" r="'+R+'"/>';
    else s+='<path class="cx-a" d="M'+cx+' '+cy+' L'+(cx+R)+' '+cy+' A'+R+' '+R+' 0 '+(t>Math.PI?1:0)+' 0 '+(cx+R*Math.cos(t)).toFixed(2)+' '+(cy-R*Math.sin(t)).toFixed(2)+' Z"/>';
    s+='<line class="cx-eje" x1="'+cx+'" y1="'+cy+'" x2="'+(cx+R)+'" y2="'+cy+'"/><text class="cx-txt-f" x="'+(cx+R/2)+'" y="'+(cy+16)+'" text-anchor="middle">r</text>';
    $('g-fig').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.unidad=unidad();
    var d=detalle(e);
    if(d.error){mostrarError(d.error==='angulo'?'angulo_'+e.unidad:d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.arco)+'<small> '+T('uni')+'</small>';
    $('r-nota').textContent=T('nota',{r:nf(+e.radio),g:nf(d.grados),t:nf(d.rad)});
    $('r-area').textContent=nf(d.area)+' '+T('uni_cuad');
    $('r-perimetro').textContent=nf(d.perimetro)+' '+T('uni');
    $('r-fraccion').textContent=nf(d.fraccion*100)+' %';
    $('r-angulo').textContent=nf(d.grados)+'° = '+nf(d.rad)+' rad';
    dibujo(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{s:nf(d.arco),a:nf(d.area)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    /* al cambiar de unidad se convierte el ángulo escrito, para conservar el mismo sector */
    var v=Number($('c-angulo').value);
    if(isFinite(v)&&v>0)$('c-angulo').value=Number((unidad()==='rad'?Math.min(v*Math.PI/180,2*Math.PI):Math.min(v*180/Math.PI,360)).toPrecision(unidad()==='rad'?10:8));
    ajustar();pintar();});});
  iniciarCopiar(ids,['unidad']);pintar();
})();
