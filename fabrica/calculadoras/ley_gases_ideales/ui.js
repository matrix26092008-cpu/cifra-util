(function(){
  var ids=['p','v','n','t'],uni={p:'kPa',v:'L',n:'mol',t:'K'},voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'p';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var m=modo();
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k===m);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a&&(a>=1e9||a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  /* Isoterma p(V) = nRT/V entre V/2 y 3V, con el estado calculado marcado. */
  function grafico(d){
    var W=320,H=200,ml=34,mr=14,mt=30,mb=28,vmax=3*d.v,pmax=2*d.p,i,v,ruta='';
    var X=function(a){return ml+a/vmax*(W-ml-mr);},Y=function(b){return H-mb-b/pmax*(H-mt-mb);};
    for(i=0;i<=40;i++){v=d.v*(0.5+2.5*i/40);ruta+=(i?'L':'M')+X(v).toFixed(1)+' '+Y(d.p*d.v/v).toFixed(1);}
    $('g-gas').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+(H-mb)+'" y2="'+(H-mb)+'"/><line class="cx-eje" x1="'+ml+'" x2="'+ml+'" y1="'+(mt-10)+'" y2="'+(H-mb)+'"/>'
      +'<path class="cx-la" d="'+ruta+'"/>'
      +'<circle class="cx-a" cx="'+X(d.v)+'" cy="'+Y(d.p)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(X(d.v)+10)+'" y="'+(Y(d.p)-6)+'">'+escapar(con('v',d.v)+' · '+con('p',d.p))+'</text>'
      +'<text class="cx-txt" x="'+(W-mr)+'" y="'+(H-8)+'" text-anchor="end">V (L)</text>'
      +'<text class="cx-txt" x="'+(ml-4)+'" y="12">p (kPa)</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var tc=_formato({maximumFractionDigits:2}).format(d.tc)+' °C',nm=_formato({notation:'scientific',maximumSignificantDigits:4}).format(d.moleculas);
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d[m]);
    $('r-nota').textContent=m==='t'?tc:'';
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    $('r-tc').textContent=tc;$('r-mol').textContent=nm;
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d[m]);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
