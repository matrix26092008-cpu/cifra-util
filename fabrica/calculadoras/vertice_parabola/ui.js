(function(){
  var ids=['modo','a','b','c','h','k','px','py'],voz=null;
  var sep=String(CFG.locale).slice(0,2)==='en'?', ':'; ';
  parametrosUrl(ids);ids.forEach(iniciarCampo);
  function n(v){var a=Math.abs(v);return a!==0&&(a>=1e12||a<1e-4)?_formato({notation:'scientific',maximumSignificantDigits:6}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function signo(v){return (v<0?' − ':' + ')+n(Math.abs(v));}
  function coef(v){return v===1?'':(v===-1?'−':(v<0?'−':'')+n(Math.abs(v)));}
  function canonica(d){
    var h=d.vertice_x,k=d.vertice_y;
    return 'y = '+coef(d.a)+(h===0?'x²':'(x'+signo(-h)+')²')+(k===0?'':signo(k));
  }
  function general(d){return 'y = '+coef(d.a)+'x²'+(d.b===0?'':(d.b<0?' − ':' + ')+(Math.abs(d.b)===1?'':n(Math.abs(d.b)))+'x')+(d.c===0?'':signo(d.c));}
  function ajustar(){
    var v=$('c-modo').value==='vertice';
    ['a','b','c'].forEach(function(k){$('b-'+k).classList.toggle('cx-oculto',v);});
    ['h','k','px','py'].forEach(function(k){$('b-'+k).classList.toggle('cx-oculto',!v);});
  }
  function grafico(d){
    var W=640,H=260,ml=10,mr=10,mt=24,mb=36,N=80,ancho=4,h0=d.vertice_x,i,pts=[],ys=[];
    for(i=0;i<=N;i++){var x=h0-ancho+2*ancho*i/N,y=d.a*(x-h0)*(x-h0)+d.vertice_y;pts.push([x,y]);ys.push(y);}
    var lo=Math.min.apply(null,ys),hi=Math.max.apply(null,ys);
    var X=function(x){return ml+(W-ml-mr)*(x-h0+ancho)/(2*ancho);},Y=function(y){return mt+(H-mt-mb)*(hi-y)/(hi-lo);};
    var svg='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    if(lo<0&&hi>0)svg+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0).toFixed(1)+'" y2="'+Y(0).toFixed(1)+'"/>';
    svg+='<line x1="'+X(h0)+'" x2="'+X(h0)+'" y1="'+mt+'" y2="'+(H-mb)+'" style="stroke:var(--cx-gris);stroke-width:1.5;stroke-dasharray:6 4"/>'
      +'<polyline fill="none" style="stroke:var(--cx-acento);stroke-width:2.5" points="'+pts.map(function(p){return X(p[0]).toFixed(1)+','+Y(p[1]).toFixed(1);}).join(' ')+'"/>'
      +'<circle cx="'+X(h0).toFixed(1)+'" cy="'+Y(d.vertice_y).toFixed(1)+'" r="5" style="fill:var(--cx-acento)"/>'
      +'<text class="cx-txt-f" x="'+X(h0)+'" y="'+(d.a>0?Y(d.vertice_y)+20:Y(d.vertice_y)-10).toFixed(1)+'" text-anchor="middle">V('+escapar(n(h0))+sep+escapar(n(d.vertice_y))+')</text>';
    [h0-ancho,h0,h0+ancho].forEach(function(v,i){svg+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(H-4)+'" text-anchor="'+['start','middle','end'][i]+'">'+escapar(n(v))+'</text>';});
    $('g-fig').innerHTML=svg+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var x=n(d.vertice_x),y=n(d.vertice_y),tipo=d.es_minimo?'minimo':'maximo';
    $('r-v').textContent='V = ('+x+sep+y+')';
    $('r-nota').textContent=T('nota_'+tipo,{y:y,x:x});
    $('r-eje').textContent='x = '+x;
    $('r-can').textContent=canonica(d);
    $('r-gen').textContent=general(d);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota_voz',{x:x,y:y,c:canonica(d)});},700);
  }
  $('c-modo').addEventListener('change',function(){ajustar();pintar();});
  escuchar('c-',ids,pintar);
  iniciarCopiar(ids);ajustar();pintar();
})();
