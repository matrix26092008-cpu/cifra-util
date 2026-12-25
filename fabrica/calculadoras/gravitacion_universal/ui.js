(function(){
  var ids=['m1','m2','r','f'],voz=null;
  var VE={f:['m1','m2','r'],r:['m1','m2','f'],m:['m1','r','f']};
  function modo(){var x=document.querySelector('input[name="modo"]:checked');return x?x.value:'f';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,y0=H-p,x1=W-12,y1=26,pts=[];
    /* F relativa (1 en la distancia calculada) entre 0,7·r y 3·r */
    function X(k){return x0+(k-0.5)/2.5*(x1-x0);}
    function Y(v){return y0-v/2.05*(y0-y1);}
    for(var k=0.7;k<=3.0001;k+=0.05)pts.push(X(k).toFixed(1)+','+Y(1/(k*k)).toFixed(1));
    $('g-modo').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-a" cx="'+X(1)+'" cy="'+Y(1)+'" r="5"/><circle class="cx-a" cx="'+X(2)+'" cy="'+Y(0.25)+'" r="4"/>'
      +'<text class="cx-txt-f" x="'+(X(1)+10)+'" y="'+(Y(1)-4)+'">r: F</text>'
      +'<text class="cx-txt-f" x="'+(X(2))+'" y="'+(Y(0.25)-10)+'">2r: F/4</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(T('eje_r'))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y1-10)+'">'+escapar(T('eje_f'))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var val={f:num(d.fuerza)+' N',m2:num(d.masa2)+' kg',r:num(d.distancia)+' m',campo:num(d.campo)+' N/kg',doble:num(d.fuerza_doble)+' N'};
    var k={f:'f',r:'r',m:'m2'}[m];
    $('r-etq').textContent=T('l_'+k);
    $('r-principal').textContent=val[k];
    ['f','m2','r','campo','doble'].forEach(function(i){$('r-'+i).textContent=val[i];$('l-'+i).classList.toggle('cx-oculto',i===k);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('l_'+k)+': '+val[k];},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
