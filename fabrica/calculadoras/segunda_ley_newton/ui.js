(function(){
  var ids=['f','m','a','p','g'],uni={f:'N',m:'kg',a:'m/s²',p:'N'},voz=null;
  var EJ={f:20,m:10,a:2};
  var VE={f:['m','a','g'],m:['f','a','g'],a:['f','m','g'],p:['m','g'],mp:['p','g']};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'f';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){
    var ve=VE[modo()];
    ids.forEach(function(k){
      $('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);
      if(poner&&k!=='g'){$('c-'+k).value=k==='p'?conf(k).valor:EJ[k];}
      sincronizar(k);
    });
  }
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d,peso){
    var W=320,H=200,p=34,x=W-p,y=p,x0=p,y0=H-p,mx=(x0+x)/2,my=(y0+y)/2;
    var ex=peso?'m':'a',ey=peso?'p':'f',vx=peso?d.masa:d.aceleracion,vy=peso?d.peso:d.fuerza;
    $('g-nw').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x+'" y2="'+y+'"/>'
      +'<circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+14)+'">'+escapar(con(ex,Math.abs(vx)))+'</text>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+30)+'">'+escapar(con(ey,Math.abs(vy)))+'</text>'
      +'<text class="cx-txt" x="'+x+'" y="'+(y0+16)+'" text-anchor="end">'+escapar(T('eje_'+ex))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y-10)+'">'+escapar(T('eje_'+ey))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var inc=m==='mp'?'m':m,peso=(m==='p'||m==='mp');
    var val={f:d.fuerza,m:d.masa,a:d.aceleracion,p:d.peso};
    $('r-etq').textContent=T(inc);
    $('r-principal').textContent=con(inc,d.resultado);
    $('r-nota').textContent=peso?'':T('p')+': '+con('p',d.peso);
    ['f','m','a','p'].forEach(function(k){
      $('l-'+k).classList.toggle('cx-oculto',val[k]===null);
      $('r-'+k).textContent=val[k]===null?'':con(k,val[k]);
    });
    grafico(d,peso);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(inc)+': '+con(inc,d.resultado);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
