(function(){
  var ids=['f','o','i'],voz=null;
  var CONV=T('conv');
  var VE={i:['f','o'],f:['o','i'],o:['f','i']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'i';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){
    var ve=VE[modo()];
    ids.forEach(function(k){
      $('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);
      if(poner){$('c-'+k).value=conf(k).valor;}
      sincronizar(k);
    });
  }
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:4}:{maximumSignificantDigits:4}).format(x);}
  function cm(x){return num(x)+' cm';}
  /* Esquema a escala: espejo a la derecha del objeto; la imagen real queda delante (izquierda) y la virtual detrás (discontinua). */
  function grafico(d){
    var dob=Math.abs(d.objeto),di=d.real?Math.abs(d.imagen):-Math.abs(d.imagen),F=d.concavo?Math.abs(d.f):-Math.abs(d.f),m=d.aumento;
    var delante=Math.max(dob,di>0?di:0,F>0?2*F:0),detras=Math.max(di<0?-di:0,F<0?-2*F:0);
    var k=Math.min(190/delante,detras>0?80/detras:1e12),xe=220,hk=56/Math.max(1,Math.abs(m));
    function X(dist){return +(xe-dist*k).toFixed(1);}
    function flecha(x,h,extra){
      var y=100-h,s=h>0?1:-1;
      return '<line class="cx-la" x1="'+x+'" x2="'+x+'" y1="100" y2="'+y.toFixed(1)+'"'+(extra||'')+'/><polygon fill="currentColor" points="'+(x-4)+','+(y+7*s).toFixed(1)+' '+(x+4)+','+(y+7*s).toFixed(1)+' '+x+','+y.toFixed(1)+'"/>';
    }
    var xo=X(dob),xi=X(di),curva=d.concavo?-18:18;
    var h='<line class="cx-eje" x1="6" x2="314" y1="100" y2="100"/>'
      +'<path fill="none" stroke="var(--cx-suave)" stroke-width="3" d="M'+(xe+curva)+' 30 Q'+(xe-curva)+' 100 '+(xe+curva)+' 170"/>';
    [[F,'F'],[2*F,'C']].forEach(function(p){h+='<circle class="cx-a" cx="'+X(p[0])+'" cy="100" r="3"/><text class="cx-txt" x="'+X(p[0])+'" y="114" text-anchor="middle">'+p[1]+'</text>';});
    h+=flecha(xo,hk,'')+flecha(xi,m*hk,d.real?'':' stroke-dasharray="4 3"')
      +'<text class="cx-txt-f" x="'+Math.min(280,Math.max(40,xo))+'" y="16" text-anchor="middle">'+escapar(T('g_objeto'))+'</text>'
      +'<text class="cx-txt-f" x="'+Math.min(280,Math.max(40,xi))+'" y="192" text-anchor="middle">'+escapar(T('g_imagen'))+'</text>';
    $('g-es').innerHTML='<svg viewBox="0 0 320 200" role="img" aria-label="'+escapar($('r-graf-titulo').textContent)+'">'+h+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;e.conv=CONV;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=cm(d.resultado);
    var tam=Math.abs(d.aumento),nat=T(d.real?'real':'virtual')+', '+T(d.aumento<0?'invertida':'derecha')+', '+T(Math.abs(tam-1)<1e-9?'igual':tam>1?'mayor':'menor');
    var val={f:cm(d.f),o:cm(d.objeto),i:cm(d.imagen),m:num(d.aumento),nat:nat,radio:cm(d.radio),tipo:T(d.concavo?'concavo':'convexo')};
    Object.keys(val).forEach(function(k){
      $('l-'+k).classList.toggle('cx-oculto',k===m);
      $('r-'+k).textContent=val[k];
    });
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+cm(d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
