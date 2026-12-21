(function(){
  var ids=['datos'],voz=null,EJ='2; 4; 4; 4; 5; 5; 7; 9',ingles=String(CFG.locale).indexOf('en')===0;
  parametrosUrl(ids,['tipo']);
  if($('c-datos').value==='')$('c-datos').value=EJ;
  /* En inglés la coma separa datos y el punto es el decimal; en los demás idiomas la coma (o el punto) es el decimal. */
  function leer(t){
    var p=String(t).split(ingles?/[\s;,]+/:/[\s;]+/).filter(function(s){return s!=='';}),out=[],i,s;
    for(i=0;i<p.length;i++){
      s=p[i];if(!/^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s))return null;
      out.push(parseFloat(s.replace(',','.')));
    }
    return out;
  }
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function tipo(){var r=document.querySelector('input[name="tipo"]:checked');return r?r.value:'muestral';}
  function puntos(D,d,s){
    var W=640,H=104,ml=28,mr=28,lo=Math.min(d.minimo,d.media-s),hi=Math.max(d.maximo,d.media+s),span=hi-lo,cuenta={},h;
    var X=function(v){return span>0?ml+(v-lo)/span*(W-ml-mr):W/2;};
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<rect class="cx-b" opacity="0.3" x="'+X(d.media-s).toFixed(1)+'" y="8" width="'+Math.max(1,X(d.media+s)-X(d.media-s)).toFixed(1)+'" height="68"/>';
    h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="76" y2="76"/>';
    h+='<line class="cx-la" x1="'+X(d.media).toFixed(1)+'" x2="'+X(d.media).toFixed(1)+'" y1="8" y2="76"/>';
    D.forEach(function(v){var k=String(v);cuenta[k]=(cuenta[k]||0)+1;h+='<circle class="cx-c" cx="'+X(v).toFixed(1)+'" cy="'+(70-(Math.min(cuenta[k],6)-1)*11)+'" r="5"/>';});
    h+='<text class="cx-txt-f" x="'+ml+'" y="96">'+escapar(num(lo))+'</text><text class="cx-txt-f" x="'+(W-mr)+'" y="96" text-anchor="end">'+escapar(num(hi))+'</text>';
    $('g-puntos').innerHTML=h+'</svg>';
  }
  function tabla(D,d){
    var est='padding:.2rem .5rem;text-align:right',h='<table style="width:100%;border-collapse:collapse"><thead><tr><th scope="col" style="'+est+'">x</th><th scope="col" style="'+est+'">x − x̄</th><th scope="col" style="'+est+'">(x − x̄)²</th></tr></thead><tbody>';
    D.slice(0,12).forEach(function(v){var q=v-d.media;h+='<tr><td style="'+est+'">'+num(v)+'</td><td style="'+est+'">'+num(q)+'</td><td style="'+est+'">'+num(q*q)+'</td></tr>';});
    $('g-tabla').innerHTML=h+'</tbody></table>';
    $('r-mas').textContent=D.length>12?T('mas_filas',{n:fmt(D.length-12,0)}):'';
  }
  function pintar(){
    var D=leer($('c-datos').value);
    if(D===null){mostrarError('formato');return;}
    var t=tipo(),d=detalle({datos:D,tipo:t});
    if(d.error){mostrarError(D.length>500?'demasiados':'datos');return;}
    mostrarError('');
    $('r-etq').textContent=T(t==='muestral'?'res_principal_m':'res_principal_p');
    $('r-principal').textContent=num(d.resultado);
    $('r-nota').textContent=T(t==='muestral'?'nota_m':'nota_p',{sc:num(d.suma_cuadrados),div:fmt(t==='muestral'?d.n-1:d.n,0),r:num(d.resultado)});
    $('r-media').textContent=num(d.media);$('r-n').textContent=fmt(d.n,0);$('r-sc').textContent=num(d.suma_cuadrados);
    $('r-vm').textContent=num(d.varianza_muestral);$('r-dm').textContent=num(d.desviacion_muestral);
    $('r-vp').textContent=num(d.varianza_poblacional);$('r-dp').textContent=num(d.desviacion_poblacional);
    puntos(D,d,d.resultado);tabla(D,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:num(d.resultado),m:num(d.media)});},700);
  }
  $('c-datos').addEventListener('input',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo']);pintar();
})();
