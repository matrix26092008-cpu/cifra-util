(function(){
  var ids=['i','l'],voz=null;
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e7||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function db(x){return fmt(Math.abs(x)<0.005?0:x,2)+' dB';}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'n';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(){
    var m=modo();
    $('f-i').classList.toggle('cx-oculto',m!=='n');$('f-l').classList.toggle('cx-oculto',m!=='i');sincronizar('l');
  }
  ajustar();
  function grafico(d){
    var W=320,H=90,x0=14,x1=306,y=44;
    function X(v){return x0+Math.max(0,Math.min(140,v))/140*(x1-x0);}
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y+'" y2="'+y+'"/>';
    [0,20,40,60,80,100,120,140].forEach(function(v){h+='<line class="cx-eje" x1="'+X(v)+'" x2="'+X(v)+'" y1="'+(y-6)+'" y2="'+(y+6)+'"/><text class="cx-txt" x="'+X(v)+'" y="'+(y+24)+'" text-anchor="middle">'+v+'</text>';});
    h+='<circle class="cx-a" cx="'+X(d.l).toFixed(1)+'" cy="'+y+'" r="7"/>'
      +'<text class="cx-txt-f" x="'+(W/2)+'" y="18" text-anchor="middle">'+escapar(db(d.l))+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(H-4)+'" text-anchor="end">dB</text></svg>';
    $('g-nivel').innerHTML=h;
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var pr=m==='n'?db(d.l):num(d.i)+' W/m²';
    $('r-etq').textContent=T(m==='n'?'res_n':'res_i');
    $('r-principal').textContent=pr;
    $('r-nota').textContent=m==='n'?T('i')+': '+num(d.i)+' W/m²':T('l')+': '+db(d.l);
    $('r-razon').textContent=num(d.razon);
    $('r-l2').textContent=db(d.l2);
    $('r-l10').textContent=db(d.l10);
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m==='n'?'res_n':'res_i')+': '+pr;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
