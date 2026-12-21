(function(){
  var ids=['numero'],voz=null,SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹'};
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function ent(x){return fmt(x,0);}
  function sup(n){return String(n).split('').map(function(c){return SUP[c]||c;}).join('');}
  function potencia(x){return ent(x.p)+(x.e>1?sup(x.e):'');}
  function barra(d,n){
    var W=640,H=88,ml=10,mr=10,ancho=W-ml-mr,ln=Math.log(n),x=ml,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.factores.forEach(function(f,i){
      var w=ancho*f.e*Math.log(f.p)/ln,cx=x+w/2;
      s+='<rect class="'+['cx-a','cx-b','cx-c'][i%3]+'" x="'+x.toFixed(1)+'" y="10" width="'+Math.max(2,w-2).toFixed(1)+'" height="30" rx="4"/>';
      if(w>=34)s+='<line class="cx-eje" x1="'+cx.toFixed(1)+'" x2="'+cx.toFixed(1)+'" y1="42" y2="52"/><text class="cx-txt-f" x="'+cx.toFixed(1)+'" y="68" text-anchor="middle">'+escapar(potencia(f))+'</text>';
      x+=w;
    });
    $('g-barras').innerHTML=s+'<text class="cx-txt" x="'+ml+'" y="'+(H-2)+'">'+escapar(T('graf_pie'))+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var n=+e.numero,tx=d.factores.map(potencia).join(' × ');
    $('r-principal').textContent=n===1?'1':tx;
    $('r-nota').textContent=n===1?T('nota_uno'):d.es_primo?T('nota_primo',{n:ent(n)}):T('nota_compuesto',{n:ent(n),f:tx});
    $('r-primo').textContent=T(d.es_primo?'si':'no');
    $('r-total').textContent=ent(d.total_factores);
    $('r-ndiv').textContent=ent(d.cantidad_divisores);
    $('r-sdiv').textContent=ent(d.suma_divisores);
    $('r-ant').textContent=d.primo_anterior?ent(d.primo_anterior):T('ninguno');
    $('r-sig').textContent=ent(d.primo_siguiente);
    var lim=120,lista=d.divisores.slice(0,lim).map(ent).join(' · ');
    $('r-divisores').textContent=lista+(d.divisores.length>lim?' … ('+T('de_total',{k:ent(lim),t:ent(d.divisores.length)})+')':'');
    if(n>1)barra(d,n);else $('g-barras').innerHTML='';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(n===1?'voz_uno':d.es_primo?'voz_primo':'voz',{n:ent(n),f:tx});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
