(function(){
  var ids=['f1','d1','f2','d2'],uni={f1:'N',d1:'m',f2:'N',d2:'m',mom:'N·m'},voz=null;
  var VE={m:['f1','d1'],f2:['f1','d1','d2'],d2:['f1','d1','f2']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'m';}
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
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function flecha(x,texto,clase){
    return '<line class="'+clase+'" x1="'+x+'" x2="'+x+'" y1="52" y2="106"/><polygon fill="currentColor" points="'+(x-6)+',100 '+(x+6)+',100 '+x+',112"/>'
      +'<text class="cx-txt-f" x="'+Math.min(282,Math.max(38,x))+'" y="42" text-anchor="middle">'+escapar(texto)+'</text>';
  }
  function cota(a,b,texto){
    return '<line class="cx-eje" x1="'+a+'" x2="'+b+'" y1="160" y2="160"/><line class="cx-eje" x1="'+a+'" x2="'+a+'" y1="155" y2="165"/><line class="cx-eje" x1="'+b+'" x2="'+b+'" y1="155" y2="165"/>'
      +'<text class="cx-txt" x="'+((a+b)/2).toFixed(1)+'" y="178" text-anchor="middle">'+escapar(texto)+'</text>';
  }
  function grafico(d){
    var dos=d.d2!==null,max=Math.max(d.d1,dos?d.d2:0)||1,largo=dos?125:250;
    function l(v){return Math.max(14,v/max*largo);}
    var eje=dos?160:285,a=+(eje-l(d.d1)).toFixed(1),b=dos?+(eje+l(d.d2)).toFixed(1):eje;
    var h='<rect x="'+a+'" y="114" width="'+(b-a).toFixed(1)+'" height="8" rx="2" fill="currentColor" fill-opacity="0.35"/>'
      +'<polygon fill="currentColor" points="'+eje+',122 '+(eje-12)+',142 '+(eje+12)+',142"/>'
      +flecha(a,con('f1',d.f1),'cx-la')+cota(a,eje,con('d1',d.d1));
    if(dos)h+=flecha(b,con('f2',d.f2),'cx-la')+cota(eje,b,con('d2',d.d2));
    $('g-pl').innerHTML='<svg viewBox="0 0 320 190" role="img" aria-label="'+escapar($('r-graf-titulo').textContent)+'">'+h+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var k=m==='m'?'mom':m;
    var val={mom:d.momento,f1:d.f1,d1:d.d1,f2:d.f2,d2:d.d2};
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=con(k,d.resultado);
    Object.keys(val).forEach(function(i){
      $('l-'+i).classList.toggle('cx-oculto',val[i]===null||i===k);
      $('r-'+i).textContent=val[i]===null?'':con(i,val[i]);
    });
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+con(k,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
