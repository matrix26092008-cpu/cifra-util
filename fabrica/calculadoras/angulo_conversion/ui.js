(function(){
  var ids=['valor','g','m','s'],voz=null;
  parametrosUrl(ids,['de','signo']);ids.forEach(iniciarCampo);
  function marcado(n,def){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:def;}
  function n8(v){return _formato({maximumSignificantDigits:8}).format(Math.abs(v)<1e-12?0:v);}
  function grafico(vuelta){
    var c=110,R=90,a=vuelta*Math.PI/180;
    function X(t,r){return (c+r*Math.cos(t)).toFixed(1);}
    function Y(t,r){return (c-r*Math.sin(t)).toFixed(1);}
    var h='<svg viewBox="0 0 220 220" style="max-width:260px" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<circle class="cx-eje" cx="'+c+'" cy="'+c+'" r="'+R+'" fill="none"/><line class="cx-eje" x1="10" x2="210" y1="'+c+'" y2="'+c+'"/><line class="cx-eje" x1="'+c+'" x2="'+c+'" y1="10" y2="210"/>';
    if(vuelta>0){
      h+='<path d="M '+c+' '+c+' L '+X(0,40)+' '+Y(0,40)+' A 40 40 0 '+(vuelta>180?1:0)+' 0 '+X(a,40)+' '+Y(a,40)+' Z" style="fill:var(--cx-acento);fill-opacity:.18;stroke:var(--cx-acento)"/>';
    }
    h+='<line x1="'+c+'" y1="'+c+'" x2="'+X(0,R)+'" y2="'+Y(0,R)+'" style="stroke:var(--cx-tinta);stroke-width:2"/>';
    h+='<line x1="'+c+'" y1="'+c+'" x2="'+X(a,R)+'" y2="'+Y(a,R)+'" style="stroke:var(--cx-acento);stroke-width:3"/><circle cx="'+X(a,R)+'" cy="'+Y(a,R)+'" r="4.5" style="fill:var(--cx-acento)"/>';
    $('g-ang').innerHTML=h+'</svg>';
  }
  function pintar(){
    var de=marcado('de','grados'),gms=de==='gms';
    $('bl-valor').classList.toggle('cx-oculto',gms);$('bl-gms').classList.toggle('cx-oculto',!gms);
    var e=leerCampos('c-',ids);e.de=de;e.signo=marcado('signo','+');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var deg=n8(d.grados)+'°',rad=n8(d.rad)+' rad',pirad=n8(d.pirad)+' π rad';
    var sg=(d.negativo?'−':'')+fmt(d.gms_g)+'° '+d.gms_m+'′ '+_formato({maximumFractionDigits:4}).format(d.gms_s)+'″';
    var a_rad=de==='grados'||gms||de==='gon';
    $('r-etq').textContent=a_rad?T('res_rad'):T('res_grados');
    $('r-principal').textContent=a_rad?rad:deg;
    $('r-nota').textContent=a_rad?'= '+pirad:'= '+sg;
    $('r-grados').textContent=deg;$('r-gms').textContent=sg;
    $('r-rad').textContent=rad+' = '+pirad;
    $('r-gon').textContent=n8(d.gon)+' gon';
    $('r-vuelta').textContent=n8(d.en_vuelta)+'°';
    grafico(d.en_vuelta);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=deg+' = '+rad;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="de"],input[name="signo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['de','signo']);pintar();
})();
