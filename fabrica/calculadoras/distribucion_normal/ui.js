(function(){
  var ids=['mu','sigma','x','a','b'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);
  function num(v){return _formato({maximumFractionDigits:6}).format(v);}
  function prob(v){return v>0&&v<1e-6?_formato({notation:'scientific',maximumSignificantDigits:4}).format(v):_formato({maximumFractionDigits:6}).format(v);}
  /* curva en unidades tipificadas, de −4 a 4; zona sombreada entre a y b, línea en x */
  function grafico(d){
    var W=320,H=180,p0=16,base=H-28;
    function X(z){return p0+(Math.max(-4,Math.min(4,z))+4)/8*(W-2*p0);}
    function Y(z){return base-Math.exp(-z*z/2)*(base-12);}
    function tramo(desde,hasta){var h='',i,z;for(i=0;i<=80;i++){z=desde+(hasta-desde)*i/80;h+=(i?'L':'M')+X(z).toFixed(1)+' '+Y(z).toFixed(1);}return h;}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    var za=Math.max(-4,Math.min(4,d.za)),zb=Math.max(-4,Math.min(4,d.zb));
    if(zb>za)h+='<path class="cx-a" d="'+tramo(za,zb)+'L'+X(zb).toFixed(1)+' '+base+'L'+X(za).toFixed(1)+' '+base+'Z"/>';
    h+='<path d="'+tramo(-4,4)+'" fill="none" stroke="currentColor" stroke-width="1.5"/>';
    h+='<line class="cx-eje" x1="'+p0+'" x2="'+(W-p0)+'" y1="'+base+'" y2="'+base+'"/>';
    h+='<line x1="'+X(d.z).toFixed(1)+'" x2="'+X(d.z).toFixed(1)+'" y1="10" y2="'+base+'" stroke="currentColor" stroke-dasharray="4 3"/>';
    [-3,-2,-1,0,1,2,3].forEach(function(z){h+='<text class="cx-txt" x="'+X(z).toFixed(1)+'" y="'+(H-10)+'" text-anchor="middle">'+z+'</text>';});
    $('g-nor').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var x=num(+e.x),a=num(+e.a),b=num(+e.b);
    $('r-etq').textContent=T('res_x',{x:x});
    $('r-principal').textContent=prob(d.menor);
    $('r-nota').textContent=T('nota',{x:x,z:num(d.z),pc:_formato({maximumFractionDigits:4}).format(100*d.menor)});
    $('r-z').textContent=num(d.z);
    $('r-etq-mayor').textContent=T('res_mayor',{x:x});$('r-mayor').textContent=prob(d.mayor);
    $('r-etq-entre').textContent=T('res_entre',{a:a,b:b});$('r-entre').textContent=prob(d.entre);
    $('r-za').textContent=num(d.za);$('r-zb').textContent=num(d.zb);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_x',{x:x})+': '+prob(d.menor);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
