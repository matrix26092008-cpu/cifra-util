(function(){
  var ids=['h','t','v0','h0','g'],voz=null;
  var VE={altura:['h','g'],tiempo:['t','g'],lanz:['v0','h0','g']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'altura';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var ve=VE[modo()];
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);sincronizar(k);});
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function grafico(d,g){
    var W=320,H=200,x0=34,x1=W-14,y0=H-30,y1=24,tt=d.tiempo,tope=d.altura_max,n=60,pts=[],i,t,y;
    function X(t){return x0+(x1-x0)*t/tt;}
    function Y(y){return y0-(y0-y1)*y/tope;}
    for(i=0;i<=n;i++){t=tt*i/n;y=Math.max(0,d.altura_ini+d.v0*t-g*t*t/2);pts.push(X(t).toFixed(1)+','+Y(y).toFixed(1));}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line stroke="var(--cx-suave)" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line stroke="var(--cx-suave)" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" points="'+pts.join(' ')+'"/>';
    if(d.t_subida>0){h+='<circle class="cx-a" cx="'+X(d.t_subida).toFixed(1)+'" cy="'+y1+'" r="4"/>';}
    h+='<text class="cx-txt-f" x="'+x0+'" y="'+(y1-10)+'">'+escapar(T('eje_y'))+': '+escapar(num(tope))+' m</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+18)+'" text-anchor="end">'+escapar(T('eje_t'))+': '+escapar(num(tt))+' s</text>'
      +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(y0+4)+'" text-anchor="end">0</text></svg>';
    $('g-cl').innerHTML=h;
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var etq=T('res_'+m),txt=num(d.resultado)+(m==='altura'?' s':' m');
    $('r-etq').textContent=etq;
    $('r-principal').textContent=txt;
    $('r-tiempo').textContent=num(d.tiempo)+' s';
    $('r-vel').textContent=num(d.velocidad)+' m/s';
    $('r-max').textContent=num(d.altura_max)+' m';
    $('l-sub').classList.toggle('cx-oculto',m!=='lanz');
    $('r-sub').textContent=num(d.t_subida)+' s';
    grafico(d,Number(e.g));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=etq+': '+txt;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
