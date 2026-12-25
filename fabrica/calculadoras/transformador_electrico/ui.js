(function(){
  var ids=['vp','np','ns','vs','isec'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'vs';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  ids.forEach(sincronizar);
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a>0&&a<1e-4)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function barras(y,titulo,a,b,uni){
    var max=Math.max(a,b)||1,h='<text class="cx-txt" x="0" y="'+y+'">'+escapar(titulo)+'</text>';
    [[a,T('primario'),'cx-a'],[b,T('secundario'),'cx-b']].forEach(function(f,i){
      var yy=y+8+i*24,w=Math.max(1,f[0]/max*150);
      h+='<rect class="'+f[2]+'" x="0" y="'+yy+'" width="'+w.toFixed(1)+'" height="14" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(w+6).toFixed(1)+'" y="'+(yy+11)+'">'+escapar(f[1]+': '+num(f[0])+' '+uni)+'</text>';
    });
    return h;
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    $('f-ns').classList.toggle('cx-oculto',m!=='vs');
    $('f-vs').classList.toggle('cx-oculto',m!=='ns');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var principal=m==='vs'?num(d.vs)+' V':num(d.ns);
    $('r-etq').textContent=T(m);
    $('r-principal').textContent=principal;
    var nota=T(d.tipo>0?'elevador':(d.tipo<0?'reductor':'igual'));
    if(m==='ns'&&Math.abs(d.ns-Math.round(d.ns))>1e-9)nota+=' '+T('no_entero');
    $('r-nota').textContent=nota;
    $('r-tens').textContent=num(d.vs)+' V';
    $('r-ip').textContent=num(d.ip)+' A';
    $('r-isec').textContent=num(d.isec)+' A';
    $('r-esp').textContent=num(d.ns);
    $('r-razon').textContent=CFG.razon==='m'?num(d.m):num(d.relacion)+' : 1';
    $('r-p').textContent=num(d.p)+' W';
    $('g-tr').innerHTML='<svg viewBox="0 0 320 140" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +barras(12,T('g_tension'),d.vp,d.vs,'V')+barras(84,T('g_corriente'),d.ip,d.isec,'A')+'</svg>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(m)+': '+principal+'. '+nota;},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
