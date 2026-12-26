(function(){
  var ids=['m','a','t','a2'],voz=null;
  var VE={t:['m','a'],a:['m','t'],m:['a','t'],c:['a','t','a2']};
  var SAL={t:'periodo',a:'semieje',m:'masa',c:'periodo2'};
  var OCULTAS={t:['periodo2','razon'],a:['periodo2','razon'],m:['periodo2','razon'],c:[]};
  function modo(){var x=document.querySelector('input[name="modo"]:checked');return x?x.value:'t';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d){
    var W=320,H=210,p=34,x0=p,y0=H-34,x1=W-12,y1=26,q=d.periodo2?d.semieje*Math.pow(d.razon,2/3):null;
    var k2=q?q/d.semieje:null,kmax=Math.max(2,k2?k2*1.15:0),vmax=Math.pow(kmax,1.5);
    function X(k){return x0+k/kmax*(x1-x0);}
    function Y(v){return y0-v/vmax*(y0-y1);}
    var pts=[];for(var i=0;i<=60;i++){var k=kmax*i/60;pts.push(X(k).toFixed(1)+','+Y(Math.pow(k,1.5)).toFixed(1));}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-a" cx="'+X(1)+'" cy="'+Y(1)+'" r="5"/><text class="cx-txt-f" x="'+X(1)+'" y="'+(Y(1)-10)+'" text-anchor="middle">1</text>';
    if(k2)h+='<circle class="cx-c" cx="'+X(k2)+'" cy="'+Y(d.razon)+'" r="5"/><text class="cx-txt-f" x="'+X(k2)+'" y="'+(Y(d.razon)-10)+'" text-anchor="middle">2</text>';
    h+='<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(T('eje_a'))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y1-10)+'">'+escapar(T('eje_t'))+'</text></svg>';
    $('g-modo').innerHTML=h;
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var dias=' '+T('uni_dias');
    var val={periodo:num(d.periodo)+dias,semieje:num(d.semieje)+' km',masa:num(d.masa)+' × 10²⁴ kg',
      periodo2:d.periodo2?num(d.periodo2)+dias:'',razon:d.razon?num(d.razon):'',velocidad:num(d.velocidad)+' km/s',constante:num(d.constante)+' s²/m³'};
    var k=SAL[m];
    $('r-etq').textContent=T('l_'+k);
    $('r-principal').textContent=val[k];
    Object.keys(val).forEach(function(i){$('r-'+i).textContent=val[i];$('l-'+i).classList.toggle('cx-oculto',i===k||OCULTAS[m].indexOf(i)>=0);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('l_'+k)+': '+val[k];},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
