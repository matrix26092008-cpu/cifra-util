(function(){
  var ids=['m','r','h'],voz=null;
  /* Masa (10²⁴ kg) y radio medio (km): NASA/JPL, Planetary Physical Parameters. */
  var PL={mercurio:[0.330103,2439.4],venus:[4.86731,6051.8],tierra:[5.97217,6371.0084],marte:[0.641691,3389.5],
    jupiter:[1898.125,69911],saturno:[568.317,58232],urano:[86.8099,25362],neptuno:[102.4092,24622]};
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function marcarPlaneta(){
    var m=+$('c-m').value,r=+$('c-r').value,s='';
    for(var k in PL)if(PL[k][0]===m&&PL[k][1]===r)s=k;
    $('c-planeta').value=s;
  }
  function grafico(e,d){
    var W=320,H=210,p=40,x0=p,y0=H-34,x1=W-12,y1=30,r=Number(e.r),h=d.distancia-r,hmax=Math.max(3*r,1.2*h);
    var top=detalle({m:e.m,r:e.r,h:0});if(top.error){$('g-modo').innerHTML='';return;}
    function X(v){return x0+v/hmax*(x1-x0);}
    function Y(v){return y0-v/(top.escape*1.08)*(y0-y1);}
    var pe=[],po=[];
    for(var i=0;i<=60;i++){var a=hmax*i/60,q=detalle({m:e.m,r:e.r,h:a});pe.push(X(a).toFixed(1)+','+Y(q.escape).toFixed(1));po.push(X(a).toFixed(1)+','+Y(q.orbital).toFixed(1));}
    $('g-modo').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" points="'+pe.join(' ')+'"/><polyline class="cx-lb" points="'+po.join(' ')+'"/>'
      +'<circle class="cx-a" cx="'+X(h)+'" cy="'+Y(d.escape)+'" r="5"/><circle class="cx-c" cx="'+X(h)+'" cy="'+Y(d.orbital)+'" r="4"/>'
      +'<text class="cx-txt-f" x="'+x1+'" y="'+y1+'" text-anchor="end">— '+escapar(T('leyenda_e'))+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y1+14)+'" text-anchor="end">- - '+escapar(T('leyenda_o'))+'</text>'
      +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(Y(top.escape)+4)+'" text-anchor="end">'+corto(top.escape)+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y0+16)+'">0</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+16)+'" text-anchor="end">'+corto(hmax)+' km</text>'
      +'<text class="cx-txt" x="'+((x0+x1)/2)+'" y="'+(y0+29)+'" text-anchor="middle">'+escapar(T('eje_h'))+'</text>'
      +'<text class="cx-txt" x="'+(x0-6)+'" y="'+(y1-14)+'">km/s</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    marcarPlaneta();
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T('l_escape');
    $('r-principal').textContent=num(d.escape)+' km/s';
    $('r-orbital').textContent=num(d.orbital)+' km/s';
    $('r-periodo').textContent=num(d.periodo)+' min';
    $('r-gravedad').textContent=num(d.gravedad)+' m/s²';
    $('r-distancia').textContent=num(d.distancia)+' km';
    grafico(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('l_escape')+': '+num(d.escape)+' km/s; '+T('l_orbital')+': '+num(d.orbital)+' km/s';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  $('c-planeta').addEventListener('change',function(){
    var p=PL[this.value];if(!p)return;
    $('c-m').value=p[0];$('c-r').value=p[1];$('c-h').value=0;ids.forEach(sincronizar);pintar();
  });
  iniciarCopiar(ids);pintar();
})();
