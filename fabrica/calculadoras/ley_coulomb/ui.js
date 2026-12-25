(function(){
  var ids=['q1','q2','r'],unis=['uq1','uq2','ur'],todos=ids.concat(unis),voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(todos);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function N(x){return num(x)+' N';}
  function grafico(d){
    var W=320,H=190,ml=14,mr=14,mt=22,mb=26;
    /* F relativa a la de la distancia actual: de 0,5 r (4 F) a 3 r (F/9) */
    function X(m){return ml+(m-0.5)/2.5*(W-ml-mr);}
    function Y(v){return H-mb-v/4*(H-mt-mb);}
    var p='';for(var i=0;i<=50;i++){var m=0.5+i*0.05;p+=(i?'L':'M')+X(m).toFixed(1)+' '+Y(1/(m*m)).toFixed(1);}
    var marcas='';[[0.5,'r/2'],[1,'r'],[2,'2r'],[3,'3r']].forEach(function(q){marcas+='<text class="cx-txt" x="'+X(q[0]).toFixed(1)+'" y="'+(H-8)+'" text-anchor="middle">'+q[1]+'</text>';});
    $('g-cou').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/>'
      +'<path class="cx-la" d="'+p+'"/><circle class="cx-a" cx="'+X(1)+'" cy="'+Y(1)+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(X(1)+9)+'" y="'+(Y(1)-5)+'">'+escapar(N(d.resultado))+'</text>'
      +'<text class="cx-txt" x="'+(X(0.5)+9)+'" y="'+(Y(4)+4)+'">'+escapar(N(4*d.resultado))+'</text>'
      +marcas+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',todos),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var s=T(d.signo>0?'repulsion':(d.signo<0?'atraccion':'nula'));
    $('r-principal').textContent=N(d.resultado);
    $('r-nota').textContent=s;
    $('r-doble').textContent=N(d.resultado/4);
    $('r-mitad').textContent=N(d.resultado*4);
    $('r-k').textContent=num(d.k)+' N·m²/C²';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+N(d.resultado)+'. '+s;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  iniciarCopiar(todos);pintar();
})();
