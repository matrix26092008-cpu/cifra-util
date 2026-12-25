(function(){
  var ids=['v0','v','a','t','s'],uni={v0:'m/s',v:'m/s',a:'m/s²',t:'s',s:'m'},voz=null;
  var EJ={v0:0,v:20,a:2,t:5,s:100},G=9.80665;
  var VE={vs:['v0','a','t'],a:['v0','v','t'],t:['v0','v','a'],ts:['v0','a','s']};
  var INC={vs:'v',a:'a',t:'t',ts:'t'};
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'vs';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function ajustar(poner){
    var ve=VE[modo()];
    ids.forEach(function(k){
      $('f-'+k).classList.toggle('cx-oculto',ve.indexOf(k)<0);
      if(poner){$('c-'+k).value=EJ[k];}
      sincronizar(k);
    });
  }
  ajustar(false);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,x1=W-p,alto=H-2*p;
    var hi=Math.max(0,d.v0,d.v),lo=Math.min(0,d.v0,d.v),r=(hi-lo)||1;
    function Y(v){return (p+(hi-v)/r*alto).toFixed(1);}
    $('g-mu').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<polygon class="cx-c" opacity="0.3" points="'+x0+','+Y(0)+' '+x0+','+Y(d.v0)+' '+x1+','+Y(d.v)+' '+x1+','+Y(0)+'"/>'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+Y(0)+'" y2="'+Y(0)+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+p+'" y2="'+(H-p)+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+Y(d.v0)+'" x2="'+x1+'" y2="'+Y(d.v)+'"/>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(p-10)+'">'+escapar('v0: '+con('v0',d.v0))+'</text>'
      +'<text class="cx-txt-f" x="'+x1+'" y="'+(p-10)+'" text-anchor="end">'+escapar('v: '+con('v',d.v))+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(H-10)+'" text-anchor="end">'+escapar('t: '+con('t',d.t))+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var inc=INC[m],nota=m==='ts'?'v':'s';
    $('r-etq').textContent=T(inc);
    $('r-principal').textContent=con(inc,d.resultado);
    $('r-nota').textContent=T(nota)+': '+con(nota,d[nota]);
    ids.forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(inc)+': '+con(inc,d.resultado)+'. '+T(nota)+': '+con(nota,d[nota]);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar(true);pintar();});});
  $('c-caida').addEventListener('click',function(){
    if(modo()==='a'){document.querySelector('input[name="modo"][value="vs"]').checked=true;ajustar(true);}
    $('c-v0').value=0;$('c-a').value=G;
    if(modo()==='t'){$('c-v').value=20;}
    if(modo()==='ts'){$('c-s').value=20;}
    ids.forEach(sincronizar);pintar();
  });
  iniciarCopiar(ids,['modo']);pintar();
})();
