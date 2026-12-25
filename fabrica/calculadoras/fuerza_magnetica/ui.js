(function(){
  var ids=['q','v','i','l','b','ang','m'],unis=['uq','uv','ul','ub','um'],voz=null;
  var conductor=CFG.conductor!==false,radio=CFG.radio!==false;
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function modo(){if(!conductor)return 'q';var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'q';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids.concat(unis),['modo']);
  function ver(k,si){var el=$('f-'+k);if(el)el.classList.toggle('cx-oculto',!si);}
  function ajustar(){
    var q=modo()==='q';
    ver('modo',conductor);
    ['q','uq','v','uv'].forEach(function(k){ver(k,q);});
    ['i','l','ul'].forEach(function(k){ver(k,!q);});
    ['m','um'].forEach(function(k){ver(k,q&&radio);});
    ['i','ang'].forEach(sincronizar);
  }
  ajustar();
  function grafico(d,a){
    var W=320,H=170,x0=12,x1=308,y0=20,y1=134,pts=[],t;
    function X(v){return x0+v/180*(x1-x0);}
    function Y(s){return y1-s*(y1-y0);}
    for(t=0;t<=180;t+=3)pts.push(X(t).toFixed(1)+','+Y(Math.sin(t*Math.PI/180)).toFixed(1));
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y1+'" y2="'+y1+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/>';
    h+='<text class="cx-txt" x="'+x0+'" y="'+(y0-6)+'">'+escapar(T('fmax'))+': '+escapar(num(d.fmax))+' N</text>';
    [0,45,90,135,180].forEach(function(v){h+='<text class="cx-txt" x="'+X(v)+'" y="'+(y1+16)+'" text-anchor="'+(v===0?'start':v===180?'end':'middle')+'">'+v+'°</text>';});
    h+='<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>';
    h+='<circle class="cx-a" cx="'+X(a).toFixed(1)+'" cy="'+Y(d.sen).toFixed(1)+'" r="5"/>';
    $('g-mag').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids.concat(unis));e.modo=modo();
    if(!radio)e.m='';
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.f)+' N';
    $('r-fmax').textContent=num(d.fmax)+' N';
    $('r-sen').textContent=num(d.sen);
    var q=e.modo==='q';
    $('li-r').classList.toggle('cx-oculto',!(q&&radio));
    if(q&&radio){
      var a=Number(e.ang);
      $('r-r-et').textContent=T(a===90?'radio':'radio_helice');
      $('r-r').textContent=d.r===null?T(e.m===''?'sin_masa':'sin_giro'):num(d.r)+' m';
    }
    grafico(d,Number(e.ang));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.f)+' N';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  escuchar('c-',unis,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids.concat(unis),['modo']);pintar();
})();
