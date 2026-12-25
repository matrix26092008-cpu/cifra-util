(function(){
  var voz=null;
  parametrosUrl(['formula']);
  function f(x,d){return _formato({minimumFractionDigits:d,maximumFractionDigits:d}).format(x);}
  function peso(x){return _formato({maximumFractionDigits:4}).format(x);}
  function grafico(d){
    var W=320,fila=26,H=d.comp.length*fila+6,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    d.comp.forEach(function(c,i){
      var y=i*fila+4,a=Math.max(1,200*c.pct/100);
      h+='<text class="cx-txt-f" x="28" y="'+(y+14)+'" text-anchor="end">'+escapar(c.el)+'</text>'
        +'<rect class="cx-a" x="36" y="'+y+'" width="'+a.toFixed(1)+'" height="18"/>'
        +'<text class="cx-txt" x="'+(42+a).toFixed(1)+'" y="'+(y+14)+'">'+escapar(f(c.pct,2)+' %')+'</text>';
    });
    $('g-comp').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle({formula:$('c-formula').value});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=f(d.M,3)+' g/mol';
    $('r-nota').textContent=T('nota_res',{atomos:fmt(d.atomos),elementos:fmt(d.elementos)});
    $('r-tabla').innerHTML=d.comp.map(function(c){
      return '<tr><th scope="row" style="text-align:left">'+escapar(c.el)+'</th><td>'+fmt(c.n)+'</td><td>'+peso(c.peso)+'</td><td>'+f(c.masa,3)+'</td><td>'+f(c.pct,2)+'</td></tr>';
    }).join('');
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+f(d.M,3)+' g/mol.';},700);
  }
  escuchar('c-',['formula'],pintar);
  Array.prototype.forEach.call($('c-ejemplos').querySelectorAll('button'),function(b){b.addEventListener('click',function(){$('c-formula').value=b.textContent;pintar();});});
  iniciarCopiar(['formula']);pintar();
})();
