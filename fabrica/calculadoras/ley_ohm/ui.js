(function(){
  var ids=['v','i','r','p'],uni={v:'V',i:'A',r:'Ω',p:'W'},voz=null;
  var EJ={v:12,i:2,r:6,p:24};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'vi';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){
    var m=modo();
    ids.forEach(function(k){
      $('f-'+k).classList.toggle('cx-oculto',m.indexOf(k)<0);
      if(poner){$('c-'+k).value=EJ[k];}
      sincronizar(k);
    });
  }
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||a<1e-4?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d){
    var W=320,H=200,p=34,x=W-p,y=p,x0=p,y0=H-p,mx=(x0+x)/2,my=(y0+y)/2;
    $('g-ohm').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+y+'" y2="'+y0+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x+'" y2="'+y+'"/>'
      +'<circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+(mx+10)+'" y="'+(my+14)+'">'+escapar(con('i',d.i)+' · '+con('v',d.v))+'</text>'
      +'<text class="cx-txt" x="'+x+'" y="'+(y0+16)+'" text-anchor="end">'+escapar('I: '+con('i',2*d.i))+'</text>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(y-10)+'">'+escapar('V: '+con('v',2*d.v))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var sal=ids.filter(function(k){return m.indexOf(k)<0;});
    $('r-etq').textContent=T(sal[0]);
    $('r-principal').textContent=con(sal[0],d[sal[0]]);
    $('r-nota').textContent=T(sal[1])+': '+con(sal[1],d[sal[1]]);
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(sal[0])+': '+con(sal[0],d[sal[0]])+'. '+T(sal[1])+': '+con(sal[1],d[sal[1]]);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
