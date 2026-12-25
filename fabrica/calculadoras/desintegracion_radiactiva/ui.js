(function(){
  var ids=['n0','semivida','t','n'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'restante';}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,x1=W-12,y0=H-p,y1=16,vmax=Math.max(5,Math.ceil(Math.min(d.vidas,60)*1.15)),i,pts=[];
    function X(v){return x0+(x1-x0)*v/vmax;}
    function Y(f){return y0-(y0-y1)*f;}
    for(i=0;i<=100;i++){var v=vmax*i/100;pts.push(X(v).toFixed(1)+','+Y(Math.pow(0.5,v)).toFixed(1));}
    var v=Math.min(d.vidas,vmax),f=Math.pow(0.5,v),px=X(v),py=Y(f),der=px>W/2;
    $('g-dr').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+Y(0.5)+'" y2="'+Y(0.5)+'" stroke-dasharray="3 3"/>'
      +'<polyline class="cx-la" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-a" cx="'+px.toFixed(1)+'" cy="'+py.toFixed(1)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(der?px-6:px+8).toFixed(1)+'" y="'+Math.max(12,py-10).toFixed(1)+'" text-anchor="'+(der?'end':'start')+'">'+escapar(num(d.n))+'</text>'
      +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(y1+4)+'" text-anchor="end">'+escapar(pct(100,0))+'</text>'
      +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(Y(0.5)+4)+'" text-anchor="end">'+escapar(pct(50,0))+'</text>'
      +'<text class="cx-txt" x="'+X(1)+'" y="'+(y0+16)+'" text-anchor="middle">T½</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(num(vmax)+' T½')+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    $('f-t').classList.toggle('cx-oculto',m!=='restante');
    $('f-n').classList.toggle('cx-oculto',m!=='tiempo');
    $('r-etq').textContent=T('res_'+m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(m==='restante'?d.n:d.t);
    $('r-nota').textContent=T('nota_pct',{p:num(d.pct)});
    $('r-n').textContent=num(d.n);$('r-des').textContent=num(d.des);$('r-t').textContent=num(d.t);
    $('r-vidas').textContent=num(d.vidas);$('r-lambda').textContent=num(d.lambda);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+m)+': '+$('r-principal').textContent+'. '+$('r-nota').textContent;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
