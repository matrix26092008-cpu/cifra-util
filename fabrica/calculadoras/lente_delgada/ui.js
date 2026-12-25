(function(){
  var ids=['f','o','i'],voz=null;
  var CONV=T('conv'),POT=T('ver_potencia')==='1',ABS=T('aumento_abs')==='1';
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
  /* Esquema a escala: lente en el centro, objeto a la izquierda, imagen donde salga (discontinua si es virtual). */
  function grafico(d){
    var dob=Math.abs(d.objeto),di=d.imagen,m=d.aumento;
    var k=140/Math.max(dob,Math.abs(di),Math.abs(d.f)),hk=62/Math.max(1,Math.abs(m));
    function X(x){return +(160+x*k).toFixed(1);}
    function flecha(x,h,clase,extra){
      var y=100-h,s=h>0?1:-1;
      return '<line class="'+clase+'" x1="'+x+'" x2="'+x+'" y1="100" y2="'+y.toFixed(1)+'"'+(extra||'')+'/><polygon fill="currentColor" points="'+(x-4)+','+(y+7*s).toFixed(1)+' '+(x+4)+','+(y+7*s).toFixed(1)+' '+x+','+y.toFixed(1)+'"/>';
    }
    var xo=X(-dob),xi=X(di),hi=m*hk;
    var h='<line class="cx-eje" x1="6" x2="314" y1="100" y2="100"/>'
      +'<line class="cx-la" x1="160" x2="160" y1="24" y2="176"/>';
    [-Math.abs(d.f),Math.abs(d.f)].forEach(function(f){h+='<circle class="cx-a" cx="'+X(f)+'" cy="100" r="3"/><text class="cx-txt" x="'+X(f)+'" y="114" text-anchor="middle">F</text>';});
    h+=flecha(xo,hk,'cx-la')+flecha(xi,hi,'cx-la',d.real?'':' stroke-dasharray="4 3"')
      +'<text class="cx-txt-f" x="'+Math.min(290,Math.max(30,xo))+'" y="16" text-anchor="middle">'+escapar(T('g_objeto'))+'</text>'
      +'<text class="cx-txt-f" x="'+Math.min(290,Math.max(30,xi))+'" y="192" text-anchor="middle">'+escapar(T('g_imagen'))+'</text>';
    $('g-ld').innerHTML='<svg viewBox="0 0 320 200" role="img" aria-label="'+escapar($('r-graf-titulo').textContent)+'">'+h+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;e.conv=CONV;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=cm(d.resultado);
    var val={f:cm(d.f),o:cm(d.objeto),i:cm(d.imagen),m:num(ABS?Math.abs(d.aumento):d.aumento),
      nat:T(d.real?'real':'virtual')+', '+T(d.aumento<0?'invertida':'derecha'),p:POT?num(d.potencia)+' '+T('uni_p'):null};
    Object.keys(val).forEach(function(k){
      $('l-'+k).classList.toggle('cx-oculto',val[k]===null||k===m);
      $('r-'+k).textContent=val[k]===null?'':val[k];
    });
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+cm(d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
