(function(){
  var ids=['datos'],voz=null;
  parametrosUrl(ids,[]);
  if($('c-datos').value==='')$('c-datos').value=T('ejemplo_datos');
  var punto=CFG.locale.indexOf('en')===0;
  /* Separadores: espacios, saltos de línea y punto y coma; en inglés, además, la coma. */
  function leer(t){
    var p=String(t).split(punto?/[\s;,]+/:/[\s;]+/).map(function(s){return s.replace(/,+$/,'');}).filter(function(s){return s!=='';});
    var num=p.every(function(s){return /^[-+−]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s);});
    return num?p.map(function(s){return parseFloat(s.replace(',','.').replace('−','-'))+0;}):p;
  }
  function dec(x){return _formato({maximumFractionDigits:6}).format(x);}
  function etiqueta(v){return typeof v==='number'?dec(v):v;}
  function por(x){return pct(100*x,1);}
  function tabla(d){
    var cab=[T('col_valor'),T('col_abs'),T('col_rel')];
    if(!d.categorico)cab.push(T('col_acu'),T('col_relacu'));
    var h='<thead><tr>'+cab.map(function(c,i){return '<th scope="col" style="text-align:'+(i?'right':'left')+'">'+escapar(c)+'</th>';}).join('')+'</tr></thead><tbody>';
    d.valores.forEach(function(v,i){
      var f=[d.absolutas[i],por(d.relativas[i])];
      if(!d.categorico)f.push(d.acumuladas[i],por(d.relativas_acumuladas[i]));
      h+='<tr><th scope="row" style="text-align:left;overflow-wrap:anywhere">'+escapar(etiqueta(v))+'</th>'+f.map(function(c){return '<td style="text-align:right">'+c+'</td>';}).join('')+'</tr>';
    });
    $('r-tabla').innerHTML=h+'</tbody>';
  }
  function barras(d){
    var k=d.distintos,W=320,H=200,ml=30,mr=6,mt=14,mb=28,paso=Math.max(1,Math.ceil(d.frecuencia_max/4)),tope=paso*Math.ceil(d.frecuencia_max/paso);
    var an=(W-ml-mr)/k,Y=function(v){return H-mb-v/tope*(H-mt-mb);},cada=Math.ceil(k/8);
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'+ejeY(W,H,ml,mr,mt,mb,tope,paso,Y);
    d.valores.forEach(function(v,i){
      var x=ml+i*an,f=d.absolutas[i];
      h+='<rect class="cx-a" x="'+(x+an*.15).toFixed(1)+'" y="'+Y(f).toFixed(1)+'" width="'+(an*.7).toFixed(1)+'" height="'+(H-mb-Y(f)).toFixed(1)+'"><title>'+escapar(etiqueta(v)+': '+f)+'</title></rect>';
      if(k<=12)h+='<text class="cx-txt-f" text-anchor="middle" x="'+(x+an/2).toFixed(1)+'" y="'+(Y(f)-3).toFixed(1)+'">'+f+'</text>';
      if(i%cada===0){var e=etiqueta(v);if(e.length>7)e=e.slice(0,6)+'…';h+='<text class="cx-txt" text-anchor="middle" x="'+(x+an/2).toFixed(1)+'" y="'+(H-mb+15)+'">'+escapar(e)+'</text>';}
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var D=leer($('c-datos').value),d=detalle({datos:D});
    if(d.error){mostrarError(D.length>500?'demasiados':d.error);return;}
    mostrarError('');
    var modas=d.valores.filter(function(v,i){return d.absolutas[i]===d.frecuencia_max;}).map(etiqueta);
    $('r-principal').textContent=fmt(d.frecuencia_max,0);
    $('r-nota').textContent=T(modas.length>1?'nota_varios':'nota_uno',{v:modas.join(' · '),p:por(d.relativa_max),n:d.n});
    $('r-n').textContent=fmt(d.n,0);
    $('r-distintos').textContent=fmt(d.distintos,0);
    tabla(d);barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-nota').textContent;},700);
  }
  $('c-datos').addEventListener('input',pintar);
  iniciarCopiar(ids,[]);pintar();
})();
