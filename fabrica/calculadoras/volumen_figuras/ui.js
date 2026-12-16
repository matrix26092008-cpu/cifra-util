(function(){
  var ids=['a','b','c'],voz=null;
  var EJ={cubo:{a:3},prisma:{a:4,b:3,c:2},cilindro:{a:2,b:5},esfera:{a:3},cono:{a:3,b:4}};
  var ETQ={cubo:['arista'],prisma:['largo','ancho','alto'],cilindro:['radio','altura'],esfera:['radio'],cono:['radio','altura']};
  function figura(){var r=document.querySelector('input[name="figura"]:checked');return r?r.value:'cubo';}
  iniciarCampo('a');iniciarCampo('b');iniciarCampo('c');
  parametrosUrl(ids,['figura']);
  function ajustar(f,poner){
    var n=ETQ[f].length,L=['l-a','l-b','l-c'];
    ['a','b','c'].forEach(function(k,i){
      var oc=i>=n;
      if(i>0)$('b-'+k).classList.toggle('cx-oculto',oc);
      if(!oc)$(L[i]).textContent=T('e_'+ETQ[f][i]);
      if(poner){$('c-'+k).value=oc?'':EJ[f][k];}
      sincronizar(k);
    });
    $('r-formula').textContent=T('formula_'+f);
  }
  var p;try{p=new URLSearchParams(location.search);}catch(e){p=null;}
  ajustar(figura(),!(p&&p.has('a')));
  function nf(x){var a=Math.abs(x);return fmt(x,a>=1000?1:(a>=1?2:4));}
  function barras(d){
    var W=640,H=120,ml=24,mw=W-2*ml,v=d.volumen,s=d.superficie,m=Math.max(v,s);
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [['volumen',v,'cx-a'],['superficie',s,'cx-c']].forEach(function(r,i){
      var y=18+i*48,w=Math.max(2,mw*r[1]/m);
      h+='<rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+mw+'" height="14" rx="7"/><rect class="'+r[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="14" rx="7"/>'
        +'<text class="cx-txt-f" x="'+ml+'" y="'+(y+32)+'">'+escapar(T('graf_'+r[0])+': '+nf(r[1]))+'</text>';
    });
    $('g-fig').innerHTML=h+'</svg>';
  }
  function pintar(){
    var f=figura(),e=leerCampos('c-',ids);e.figura=f;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.volumen)+'<small>'+T('uni_cub')+'</small>';
    $('r-nota').textContent=T('nota_'+f,{a:fmt(+e.a,2),b:fmt(+e.b,2),c:fmt(+e.c,2),r:nf(d.volumen)});
    $('r-superficie').textContent=nf(d.superficie)+' '+T('uni_cuad');
    $('r-litros').textContent=nf(d.volumen)+' '+T('uni_litros');
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:T('f_'+f),v:nf(d.volumen),s:nf(d.superficie)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="figura"]'),function(r){r.addEventListener('change',function(){ajustar(figura(),true);pintar();});});
  iniciarCopiar(ids,['figura']);pintar();
})();
