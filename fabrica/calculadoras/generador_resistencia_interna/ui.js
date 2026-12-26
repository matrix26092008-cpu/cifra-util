(function(){
  var ids=['fem','r','rext','i','i1','v1','i2','v2'],voz=null;
  var usa={rext:['fem','r','rext'],i:['fem','r','i'],dos:['i1','v1','i2','v2']};
  var uni={fem:'V',r_int:'Ω',i:'A',v:'V',r_ext:'Ω',p_gen:'W',p_int:'W',p_ext:'W',i_cc:'A'};
  function modo(){var x=document.querySelector('input[name="modo"]:checked');return x?x.value:'rext';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e7||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d,puntos){
    /* Recta V = ε − I·r, con los puntos de funcionamiento o de medida */
    var x0=34,y0=150,x1=300,y1=30,imax=d.i_cc!==null?d.i_cc:0;
    puntos.forEach(function(p){imax=Math.max(imax,p[0]);});
    if(!(imax>0))imax=1;
    function X(i){return x0+(x1-x0)*i/imax;}
    function Y(v){return y0-(y0-y1)*v/d.fem;}
    var fin=d.i_cc!==null?d.i_cc:imax;
    var h='<svg viewBox="0 0 320 180" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y1+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y1+'" x2="'+X(fin).toFixed(1)+'" y2="'+Y(d.fem-fin*d.r_int).toFixed(1)+'"/>';
    puntos.forEach(function(p){h+='<circle class="cx-a" cx="'+X(p[0]).toFixed(1)+'" cy="'+Y(p[1]).toFixed(1)+'" r="5"/>';});
    h+='<text class="cx-txt-f" x="'+(x0+6)+'" y="'+(y1-8)+'">'+escapar('ε = '+num(d.fem)+' V')+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(y0+18)+'" text-anchor="end">'+escapar('I (A)'+(d.i_cc!==null?' · '+num(d.i_cc):''))+'</text></svg>';
    $('g-gen').innerHTML=h;
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',usa[m].indexOf(k)<0);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    for(var k in uni){
      $('li-'+k).classList.toggle('cx-oculto',d[k]===null);
      if(d[k]!==null)$('r-'+k).textContent=num(d[k])+' '+uni[k];
    }
    var clave={rext:'i',i:'v',dos:'r_int'}[m],txt=num(d.resultado)+' '+uni[clave];
    $('r-etq').textContent=T('res_'+clave);
    $('r-principal').textContent=txt;
    grafico(d,m==='dos'?[[+e.i1,+e.v1],[+e.i2,+e.v2]]:[[d.i,d.v]]);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res_'+clave)+': '+txt;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
