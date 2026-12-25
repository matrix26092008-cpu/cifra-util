(function(){
  var ids=['L','T','g'],uni={L:'m',T:'s',g:'m/s²',f:'Hz'},voz=null;
  var VE={T:['L','g'],L:['T','g'],g:['L','T']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'T';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,x1=W-p,y0=H-p,Lm=2*d.L,Tm=2*Math.PI*Math.sqrt(Lm/d.g),pts=[];
    function X(L){return (x0+L/Lm*(x1-x0)).toFixed(1);}
    function Y(t){return (y0-t/Tm*(y0-p)).toFixed(1);}
    for(var i=0;i<=40;i++){var L=Lm*i/40;pts.push(X(L)+','+Y(2*Math.PI*Math.sqrt(L/d.g)));}
    $('g-pe').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+p+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-c" cx="'+X(d.L)+'" cy="'+Y(d.T)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+X(d.L)+'" y="'+(+Y(d.T)-10)+'" text-anchor="middle">'+escapar(con('T',d.T))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(p-10)+'">T (s)</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(H-10)+'" text-anchor="end">'+escapar('L: '+con('L',Lm))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(m,d.resultado);
    $('r-nota').textContent=m==='T'?T('f')+': '+con('f',d.f):T('T')+': '+con('T',d.T);
    ['L','T','g','f'].forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(m,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
