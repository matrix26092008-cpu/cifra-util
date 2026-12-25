(function(){
  var ids=['dh','ds','t'],voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function grafico(d){
    /* Recta ΔG frente a T (ΔH y ΔS constantes): por debajo del cero, reacción espontánea. */
    var W=320,H=200,l=12,r=12,a=18,b=32,tmax=Math.max(600,1.2*d.t,d.teq===null?0:1.5*d.teq);
    var g0=d.dh,g1=d.dh-tmax*d.ds/1000,m=Math.max(Math.abs(g0),Math.abs(g1),Math.abs(d.dg))||1;
    function X(t){return l+t/tmax*(W-l-r);}
    function Y(g){return a+(m-g)/(2*m)*(H-a-b);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<line class="cx-eje" x1="'+l+'" x2="'+(W-r)+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/><line class="cx-eje" x1="'+l+'" x2="'+l+'" y1="'+a+'" y2="'+(H-b)+'"/>'
      +'<line class="cx-la" x1="'+X(0)+'" y1="'+Y(g0).toFixed(1)+'" x2="'+X(tmax)+'" y2="'+Y(g1).toFixed(1)+'"/>'
      +'<circle class="cx-a" cx="'+X(d.t).toFixed(1)+'" cy="'+Y(d.dg).toFixed(1)+'" r="5"/>';
    if(d.teq!==null)h+='<line class="cx-lb" x1="'+X(d.teq).toFixed(1)+'" x2="'+X(d.teq).toFixed(1)+'" y1="'+a+'" y2="'+(H-b)+'"/>';
    h+='<text class="cx-txt" x="'+(l+4)+'" y="12">ΔG (kJ/mol)</text><text class="cx-txt" x="'+(W-r)+'" y="'+(H-b+14)+'" text-anchor="end">'+escapar(num(tmax))+' K</text>'
      +'<text class="cx-txt-f" x="'+(W/2)+'" y="'+(H-3)+'" text-anchor="middle">'+escapar(num(d.t)+' K: '+num(d.dg)+' kJ/mol')+'</text></svg>';
    $('g-gib').innerHTML=h;
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var nota=T(d.signo<0?'nota_neg':(d.signo>0?'nota_pos':'nota_cero')),kj=function(x){return num(x)+' kJ/mol';};
    $('r-principal').textContent=kj(d.dg);
    $('r-nota').textContent=nota;
    $('r-dh').textContent=kj(d.dh);
    $('r-tds').textContent=kj(d.tds);
    $('r-teq').textContent=d.teq===null?T('sin_teq'):num(d.teq)+' K';
    $('r-rango').textContent=T('reg_'+d.regimen,d.teq===null?{}:{t:num(d.teq)+' K'});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+kj(d.dg)+'. '+nota;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
