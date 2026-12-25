(function(){
  var ids=['m','k','T'],uni={m:'kg',k:'N/m',T:'s',f:'Hz',w:'rad/s'},voz=null;
  var VE={T:['m','k'],m:['T','k'],k:['m','T']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'T';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.forEach(function(x){$('f-'+x).classList.toggle('cx-oculto',ve.indexOf(x)<0);sincronizar(x);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function con(c,x){return num(x)+' '+uni[c];}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,x1=W-p,y0=H-p,mm=2*d.m,Tm=2*Math.PI*Math.sqrt(mm/d.k),pts=[];
    function X(v){return (x0+v/mm*(x1-x0)).toFixed(1);}
    function Y(t){return (y0-t/Tm*(y0-p)).toFixed(1);}
    for(var i=0;i<=40;i++){var v=mm*i/40;pts.push(X(v)+','+Y(2*Math.PI*Math.sqrt(v/d.k)));}
    $('g-mu').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+p+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-c" cx="'+X(d.m)+'" cy="'+Y(d.T)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+X(d.m)+'" y="'+(+Y(d.T)-10)+'" text-anchor="middle">'+escapar(con('T',d.T))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(p-10)+'">T (s)</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(H-10)+'" text-anchor="end">'+escapar('m: '+con('m',mm))+'</text></svg>';
  }
  function pintar(){
    var mo=modo(),e=leerCampos('c-',ids);e.modo=mo;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(mo);
    $('r-principal').textContent=con(mo,d.resultado);
    $('r-nota').textContent=mo==='T'?T('f')+': '+con('f',d.f):T('T')+': '+con('T',d.T);
    ['m','k','T','f','w'].forEach(function(c){$('r-'+c).textContent=con(c,d[c]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(mo)+': '+con(mo,d.resultado);},700);
  }
  ids.forEach(function(x){ligarCampo(x,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
