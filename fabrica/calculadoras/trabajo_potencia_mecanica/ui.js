(function(){
  var ids=['f','d','t','ang'],voz=null,conAng=I18N.t.con_angulo==='1';
  ids.forEach(iniciarCampo);
  parametrosUrl(ids);
  if(!conAng){$('f-ang').classList.add('cx-oculto');$('c-ang').value=0;}
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a!==0&&(a>=1e9||a<1e-3)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function grafico(d){
    var W=320,H=200,p=34,x0=p,x1=W-p,neg=d.w<0,cero=d.w===0,y0=neg?p:H-p,y1=cero?y0:(neg?H-p:p),mx=(x0+x1)/2,my=(y0+y1)/2;
    $('g-tp').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<line class="cx-eje" x1="'+x0+'" x2="'+x1+'" y1="'+y0+'" y2="'+y0+'"/><line class="cx-eje" x1="'+x0+'" x2="'+x0+'" y1="'+p+'" y2="'+(H-p)+'"/>'
      +'<line class="cx-la" x1="'+x0+'" y1="'+y0+'" x2="'+x1+'" y2="'+y1+'"/>'
      +'<circle class="cx-a" cx="'+mx+'" cy="'+my+'" r="5"/>'
      +'<text class="cx-txt-f" x="'+mx+'" y="'+(neg?my-12:my+(cero?-12:18))+'">'+escapar(num(d.d)+' m · '+num(d.w)+' J')+'</text>'
      +'<text class="cx-txt" x="'+x1+'" y="'+(neg?y0-8:H-p+16)+'" text-anchor="end">'+escapar(num(2*d.d)+' m')+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);if(!conAng)e.ang=0;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.w)+' J';
    $('r-nota').textContent=T('p')+': '+num(d.p)+' W';
    $('r-w').textContent=num(d.w)+' J';$('r-p').textContent=num(d.p)+' W';$('r-fu').textContent=num(d.fu)+' N';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('w')+': '+num(d.w)+' J. '+T('p')+': '+num(d.p)+' W';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
