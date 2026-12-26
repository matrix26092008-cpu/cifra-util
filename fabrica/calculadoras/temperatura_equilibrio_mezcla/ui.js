(function(){
  var ids=['m1','c1','t1','m2','c2','t2'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(t1,t2,tf){
    var W=320,H=90,p=30,lo=Math.min(t1,t2),hi=Math.max(t1,t2);
    function X(t){return hi>lo?p+(t-lo)/(hi-lo)*(W-2*p):W/2;}
    function punto(t,et,cl,y){return '<circle class="'+cl+'" cx="'+X(t).toFixed(1)+'" cy="45" r="6" stroke="var(--cx-suave)"/><text class="cx-txt-f" x="'+X(t).toFixed(1)+'" y="'+y+'" text-anchor="middle">'+escapar(et+' '+num(t)+' °C')+'</text>';}
    $('g-mz').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line x1="'+p+'" x2="'+(W-p)+'" y1="45" y2="45" stroke="var(--cx-suave)" stroke-width="2"/>'
      +punto(t1,'T₁','cx-b',26)+punto(t2,'T₂','cx-b',26)+punto(tf,'Tf','cx-a',72)+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.resultado)+' °C';
    $('r-nota').textContent=T(d.calor>0?'cede1':d.calor<0?'cede2':'igual');
    $('r-q').textContent=num(Math.abs(d.kj))+' kJ';
    $('r-dt1').textContent=num(d.dt1)+' °C';
    $('r-dt2').textContent=num(d.dt2)+' °C';
    $('r-k1').textContent=num(d.capacidad1)+' J/°C';
    $('r-k2').textContent=num(d.capacidad2)+' J/°C';
    grafico(Number(e.t1),Number(e.t2),d.resultado);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.resultado)+' °C';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
