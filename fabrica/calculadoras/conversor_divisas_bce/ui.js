(function(){
  var ids=['importe','de','a','fecha'],voz=null,FECHAS=DATOS.fechas,N=FECHAS.length;
  var nombres=null;try{nombres=new Intl.DisplayNames([CFG.locale],{type:'currency'});}catch(e){nombres=null;}
  function nombre(c){var n=null;try{n=nombres?nombres.of(c):null;}catch(e){n=null;}return (n&&n!==c)?c+' · '+n:c;}
  var fechaFmt=null;try{fechaFmt=new Intl.DateTimeFormat(CFG.locale,{day:'numeric',month:'long',year:'numeric',timeZone:'UTC'});}catch(e){fechaFmt=null;}
  var mesFmt=null;try{mesFmt=new Intl.DateTimeFormat(CFG.locale,{month:'short',timeZone:'UTC'});}catch(e){mesFmt=null;}
  function fecha(f){var d=new Date(f+'T00:00:00Z');return fechaFmt?fechaFmt.format(d):f;}
  function mes(f){var d=new Date(f+'T00:00:00Z');return mesFmt?mesFmt.format(d):f.slice(5,7);}
  function dinero2(x,c){var a=Math.abs(x),d=a>=1?undefined:4,o={style:'currency',currency:c,currencyDisplay:'code'};if(d!==undefined){o.minimumFractionDigits=d;o.maximumFractionDigits=d;}return _formato(o).format(x);}
  function tasa(x){var a=Math.abs(x),d=a>=100?2:(a>=1?4:(a>=0.01?5:7));return _formato({minimumFractionDigits:d,maximumFractionDigits:d}).format(x);}
  /* divisas: euro, dólar y libra primero; el resto por código */
  var cods=['EUR'].concat(DATOS.monedas),primeras=['EUR','USD','GBP'];
  cods.sort(function(x,y){var i=primeras.indexOf(x),j=primeras.indexOf(y);if(i>=0||j>=0)return (i<0?9:i)-(j<0?9:j);return x<y?-1:1;});
  function llenar(sel){sel.innerHTML=cods.map(function(c){return '<option value="'+c+'">'+escapar(nombre(c))+'</option>';}).join('');}
  llenar($('c-de'));llenar($('c-a'));
  $('c-fecha').innerHTML=FECHAS.slice().reverse().map(function(f,i){return '<option value="'+f+'">'+escapar(fecha(f)+(i===0?' · '+T('ultimo'):''))+'</option>';}).join('');
  var ok=function(c){return c==='EUR'||DATOS.monedas.indexOf(c)>=0;};
  var de0=ok(CFG.moneda)?CFG.moneda:'EUR',a0=ok(CFG.a_defecto)?CFG.a_defecto:'USD';
  $('c-de').value=de0;$('c-a').value=a0;$('c-fecha').value=DATOS.ultimo;
  iniciarCampo('importe');
  var antes={de:$('c-de').value,a:$('c-a').value,fecha:$('c-fecha').value};
  parametrosUrl(ids);
  ['de','a','fecha'].forEach(function(k){if(!$('c-'+k).value)$('c-'+k).value=antes[k];});
  sincronizar('importe');
  $('r-rango').textContent=T('rango',{a:fecha(FECHAS[0]),b:fecha(DATOS.ultimo)});
  function linea(de,a,f){
    var pts=serieTipo(de,a),n=pts.length,W=640,H=250,ml=58,mr=14,mt=12,mb=28,mn=1e18,mx=-1e18;
    pts.forEach(function(p){mn=Math.min(mn,p.tipo);mx=Math.max(mx,p.tipo);});
    var pad=(mx-mn)*0.12||Math.abs(mx)*0.02;mn-=pad;mx+=pad;
    var X=function(i){return n===1?ml+(W-ml-mr)/2:ml+i/(n-1)*(W-ml-mr);},Y=function(v){return mt+(1-(v-mn)/(mx-mn))*(H-mt-mb);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf',{de:de,a:a}))+'">',l='',k=-1;
    for(var g=0;g<=3;g++){var v=mn+(mx-mn)*g/3;h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(v).toFixed(1)+'" y2="'+Y(v).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-8)+'" y="'+(Y(v)+4).toFixed(1)+'" text-anchor="end">'+tasa(v)+'</text>';}
    var ult='';
    pts.forEach(function(p,i){
      l+=(i?'L':'M')+X(i).toFixed(1)+' '+Y(p.tipo).toFixed(1);
      if(p.fecha===f)k=i;
      var m=p.fecha.slice(0,7);
      if(m!==ult){ult=m;h+='<text class="cx-txt" x="'+X(i).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+escapar(mes(p.fecha))+'</text>';}
    });
    h+='<path class="cx-la" d="'+l+'"/>';
    if(k>=0)h+='<circle class="cx-a" cx="'+X(k).toFixed(1)+'" cy="'+Y(pts[k].tipo).toFixed(1)+'" r="4.5"/>';
    h+='<line class="cx-guia cx-eje" y1="'+mt+'" y2="'+(H-mb)+'" style="display:none;stroke:var(--cx-gris)"/></svg>';
    $('g-linea').innerHTML=h;
    var leer=$('r-leer');leer.textContent='';
    interactivo($('g-cont'),W,n,X,function(i){var p=pts[i];return {x:X(i),texto:T('leer',{f:fecha(p.fecha),t:tasa(p.tipo),de:de,a:a})};});
    return pts;
  }
  function pintar(){
    var e={importe:$('c-importe').value,de:$('c-de').value,a:$('c-a').value,fecha:$('c-fecha').value};
    $('u-importe').textContent=e.de;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-final').textContent=dinero2(d.resultado,e.a);
    $('r-nota').textContent=T('nota_cifra',{i:dinero2(+e.importe,e.de),r:dinero2(d.resultado,e.a),f:fecha(d.fecha)});
    $('r-tipo').textContent='1 '+e.de+' = '+tasa(d.tipo)+' '+e.a;
    $('r-inverso').textContent='1 '+e.a+' = '+tasa(d.tipo_inverso)+' '+e.de;
    $('r-eur').textContent=dinero2(d.importe_eur,'EUR');
    $('r-fecha').textContent=fecha(d.fecha);
    $('g-titulo').textContent=T('graf_titulo',{de:e.de,a:e.a});
    var pts=linea(e.de,e.a,d.fecha);
    $('r-tabla').innerHTML=pts.slice(-15).reverse().map(function(p){return '<tr><td>'+escapar(fecha(p.fecha))+'</td><td class="n">'+tasa(p.tipo)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:dinero2(+e.importe,e.de),r:dinero2(d.resultado,e.a),f:fecha(d.fecha)});},700);
  }
  ligarCampo('importe',pintar);
  ['c-de','c-a','c-fecha'].forEach(function(k){$(k).addEventListener('change',pintar);});
  $('c-invertir').addEventListener('click',function(){var x=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=x;pintar();});
  iniciarCopiar(ids);pintar();
})();
