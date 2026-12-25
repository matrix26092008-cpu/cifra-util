(function(){
  var ids=['w','v','per','hz','r','m'],voz=null;
  function dato(){var x=document.querySelector('input[name="dato"]:checked');return x?x.value:'w';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['dato']);
  function ajustar(){
    var d=dato();
    ['w','v','per','hz'].forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',k!==d);});
    ids.forEach(sincronizar);
  }
  ajustar();
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d){
    var W=320,H=200,cx=130,cy=104,R=70,px=cx+R,py=cy;
    function flecha(x1,y1,x2,y2){
      var a=Math.atan2(y2-y1,x2-x1),p=function(g){return (x2-9*Math.cos(a+g)).toFixed(1)+','+(y2-9*Math.sin(a+g)).toFixed(1);};
      return '<line class="cx-la" x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'"/><polyline class="cx-la" fill="none" points="'+p(0.45)+' '+x2+','+y2+' '+p(-0.45)+'"/>';
    }
    $('g-dato').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<circle class="cx-eje" fill="none" cx="'+cx+'" cy="'+cy+'" r="'+R+'"/>'
      +'<circle class="cx-a" cx="'+cx+'" cy="'+cy+'" r="3"/>'
      +flecha(px,py,px,py-64)+flecha(px,py,px-44,py)
      +'<circle class="cx-a" cx="'+px+'" cy="'+py+'" r="6"/>'
      +'<text class="cx-txt-f" x="'+(px+8)+'" y="'+(py-48)+'">v</text>'
      +'<text class="cx-txt-f" x="'+(px-30)+'" y="'+(py-8)+'">a</text>'
      +'<text class="cx-txt" x="'+cx+'" y="'+(cy+20)+'" text-anchor="middle">r = '+escapar(num(d.velocidad/d.omega))+' m</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.dato=dato();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var val={ac:num(d.aceleracion)+' m/s²',w:num(d.omega)+' rad/s',v:num(d.velocidad)+' m/s',per:num(d.periodo)+' s',hz:num(d.frecuencia)+' Hz',fc:d.fuerza===null?'':num(d.fuerza)+' N'};
    $('r-etq').textContent=T('l_ac');
    $('r-principal').textContent=val.ac;
    ['ac','w','v','per','hz','fc'].forEach(function(i){$('r-'+i).textContent=val[i];$('l-'+i).classList.toggle('cx-oculto',i==='ac'||val[i]==='');});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('l_ac')+': '+val.ac;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="dato"]'),function(x){x.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['dato']);pintar();
})();
