(function(){
  var ids=['a','b'],voz=null;
  var EJ={hipotenusa:{a:3,b:4},cateto:{a:3,b:5}};
  function buscar(){var r=document.querySelector('input[name="buscar"]:checked');return r?r.value:'hipotenusa';}
  iniciarCampo('a');iniciarCampo('b');
  parametrosUrl(ids,['buscar']);
  function ajustar(m,poner){
    $('l-a').textContent=T(m==='hipotenusa'?'cateto_a':'cateto_conocido');
    $('l-b').textContent=T(m==='hipotenusa'?'cateto_b':'hipotenusa');
    $('r-etq').textContent=T(m==='hipotenusa'?'res_hipotenusa':'res_cateto');
    if(poner){$('c-a').value=EJ[m].a;$('c-b').value=EJ[m].b;}
    sincronizar('a');sincronizar('b');
  }
  var p;try{p=new URLSearchParams(location.search);}catch(e){p=null;}
  ajustar(buscar(),!(p&&p.has('a')));
  function nf(x){var a=Math.abs(x);return fmt(x,a>=1000?1:(a>=1?3:5));}
  function dibujo(d,m){
    var W=640,H=210,mx=300,my=150,k=Math.min(mx/d.cateto_b,my/d.cateto_a),w=d.cateto_b*k,h=d.cateto_a*k,x0=(W-w)/2,y0=(H+h)/2;
    var s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<polygon class="cx-a" points="'+x0+','+y0+' '+(x0+w)+','+y0+' '+x0+','+(y0-h)+'"/>'
      +'<path class="cx-eje" fill="none" d="M'+(x0+12)+','+y0+' v-12 h-12"/>'
      +'<text class="cx-txt-f" x="'+(x0-8)+'" y="'+(y0-h/2)+'" text-anchor="end">'+escapar(nf(d.cateto_a))+'</text>'
      +'<text class="cx-txt-f" x="'+(x0+w/2)+'" y="'+(y0+20)+'" text-anchor="middle">'+escapar(nf(d.cateto_b))+'</text>'
      +'<text class="cx-txt-f" x="'+(x0+w/2+12)+'" y="'+(y0-h/2-8)+'">'+escapar(nf(d.hipotenusa))+'</text></svg>';
    $('g-tri').innerHTML=s;
  }
  function pintar(){
    var m=buscar(),e=leerCampos('c-',ids);e.buscar=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error==='b'&&m==='cateto'?'b_cateto':d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.lado)+'<small>'+T('uni')+'</small>';
    $('r-nota').textContent=T('nota_'+m,{a:nf(+e.a),b:nf(+e.b),r:nf(d.lado)});
    $('r-area').textContent=nf(d.area)+' '+T('uni_cuad');
    $('r-perimetro').textContent=nf(d.perimetro)+' '+T('uni');
    dibujo(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_'+m,{r:nf(d.lado)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="buscar"]'),function(r){r.addEventListener('change',function(){ajustar(buscar(),true);pintar();});});
  iniciarCopiar(ids,['buscar']);pintar();
})();
