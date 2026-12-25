(function(){
  var ids=['v0','ang','h','g'],uni={R:'m',t:'s',H:'m',ts:'s',vf:'m/s'},voz=null;
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:5}).format(x);}
  function con(k,x){return num(x)+' '+uni[k];}
  function grafico(d,h,g){
    var W=320,H=200,p=34,x0=p,x1=W-p,y0=H-p,Rm=d.R>1e-9?d.R:1,Hm=d.H>1e-9?d.H:1,pts=[];
    function X(x){return (x0+x/Rm*(x1-x0)).toFixed(1);}
    function Y(y){return (y0-Math.max(0,y)/Hm*(y0-p)).toFixed(1);}
    for(var i=0;i<=60;i++){var t=d.t*i/60;pts.push(X(d.vx*t)+','+Y(h+d.vy*t-0.5*g*t*t));}
    $('g-ti').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+p+'" y2="'+y0+'"/>'
      +'<polyline class="cx-la" fill="none" points="'+pts.join(' ')+'"/>'
      +'<circle class="cx-c" cx="'+X(d.vx*d.ts)+'" cy="'+Y(d.H)+'" r="4"/>'
      +'<text class="cx-txt" x="'+x0+'" y="'+(p-10)+'">'+escapar(T('H')+': '+con('H',d.H))+'</text>'
      +'<text class="cx-txt-f" x="'+x1+'" y="'+(H-10)+'" text-anchor="end">'+escapar(T('R')+': '+con('R',d.R))+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-etq').textContent=T('R');
    $('r-principal').textContent=con('R',d.R);
    $('r-nota').textContent=T('t')+': '+con('t',d.t);
    ['R','t','H','ts','vf'].forEach(function(k){$('r-'+k).textContent=con(k,d[k]);});
    grafico(d,Number(e.h),Number(e.g));
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('R')+': '+con('R',d.R)+'. '+T('t')+': '+con('t',d.t);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  $('c-horizontal').addEventListener('click',function(){$('c-ang').value=0;sincronizar('ang');pintar();});
  iniciarCopiar(ids);pintar();
})();
