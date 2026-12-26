(function(){
  var ids=['mm','z','i','t'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function grafico(d,t){
    var W=320,H=190,ml=52,mr=12,mt=18,mb=30,es=escala(d.m*2),X=function(v){return ml+v/(2*t)*(W-ml-mr);},Y=function(v){return H-mb-v/es.tope*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var v=0;v<=es.tope*1.000001;v+=es.paso)h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-6)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+escapar(_formato({maximumSignificantDigits:3,notation:es.tope>=1e5||es.tope<1e-3?'scientific':'standard'}).format(v))+'</text>';
    h+='<line x1="'+X(0)+'" y1="'+Y(0)+'" x2="'+X(2*t)+'" y2="'+Y(2*d.m).toFixed(1)+'" stroke="var(--cx-suave)" stroke-width="2"/>';
    h+='<circle class="cx-a" cx="'+X(t).toFixed(1)+'" cy="'+Y(d.m).toFixed(1)+'" r="6"/>';
    h+='<text class="cx-txt" x="'+X(0)+'" y="'+(H-10)+'">0</text><text class="cx-txt" x="'+X(t).toFixed(1)+'" y="'+(H-10)+'" text-anchor="middle">'+escapar(num(t))+' min</text><text class="cx-txt" x="'+(W-mr)+'" y="'+(H-10)+'" text-anchor="end">'+escapar(num(2*t))+'</text>';
    h+='<text class="cx-txt" x="4" y="11">g</text></svg>';
    $('g-graf').innerHTML=h;
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var txt=num(d.m)+' g';
    $('r-principal').textContent=txt;
    $('r-nota').textContent=T('nota');
    $('r-q').textContent=num(d.q)+' C';
    $('r-ne').textContent=num(d.ne)+' mol';
    $('r-n').textContent=num(d.n)+' mol';
    grafico(d,Number(e.t));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+txt+'.';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
