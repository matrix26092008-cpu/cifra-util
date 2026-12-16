(function(){
  var ids=['a','b','c'],voz=null;
  var EJ={cuadrado:{a:5},rectangulo:{a:8,b:5},triangulo:{a:13,b:14,c:15},circulo:{a:5}};
  var ETQ={cuadrado:['lado'],rectangulo:['base','altura'],triangulo:['lado_a','lado_b','lado_c'],circulo:['radio']};
  function figura(){var r=document.querySelector('input[name="figura"]:checked');return r?r.value:'cuadrado';}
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
    $('r-etq-per').textContent=T(f==='circulo'?'res_circunferencia':'res_perimetro');
    $('r-formula').textContent=T('formula_'+f);
  }
  var p;try{p=new URLSearchParams(location.search);}catch(e){p=null;}
  ajustar(figura(),!(p&&p.has('a')));
  function nf(x){var a=Math.abs(x);return fmt(x,a>=1000?1:(a>=1?2:4));}
  function dibujo(f,e,d){
    var W=640,H=190,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var a=+e.a,b=+e.b,c=+e.c,mx=130,k,cx=W/2,cy=H/2;
    if(f==='cuadrado'){k=mx/a;s+='<rect class="cx-a" x="'+(cx-a*k/2)+'" y="'+(cy-a*k/2)+'" width="'+a*k+'" height="'+a*k+'"/>';}
    else if(f==='rectangulo'){k=Math.min(mx*2/a,mx/b);s+='<rect class="cx-a" x="'+(cx-a*k/2)+'" y="'+(cy-b*k/2)+'" width="'+a*k+'" height="'+b*k+'"/>';}
    else if(f==='circulo'){k=mx/(2*a);s+='<circle class="cx-a" cx="'+cx+'" cy="'+cy+'" r="'+a*k+'"/><line class="cx-eje" x1="'+cx+'" y1="'+cy+'" x2="'+(cx+a*k)+'" y2="'+cy+'"/><text class="cx-txt-f" x="'+(cx+a*k/2)+'" y="'+(cy-6)+'" text-anchor="middle">r</text>';}
    else{
      var x=(a*a+c*c-b*b)/(2*c),h=Math.sqrt(Math.max(0,a*a-x*x));k=Math.min(mx*2/c,mx*1.4/Math.max(h,1e-9));
      var X=cx-c*k/2,Y=cy+h*k/2;
      s+='<polygon class="cx-a" points="'+X+','+Y+' '+(X+c*k)+','+Y+' '+(X+x*k)+','+(Y-h*k)+'"/>';
    }
    $('g-fig').innerHTML=s+'</svg>';
  }
  function pintar(){
    var f=figura(),e=leerCampos('c-',ids);e.figura=f;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.area)+'<small>'+T('uni_cuad')+'</small>';
    $('r-nota').textContent=T('nota_'+f,{a:fmt(+e.a,2),b:fmt(+e.b,2),c:fmt(+e.c,2),r:nf(d.area)});
    $('r-perimetro').textContent=nf(d.perimetro)+' '+T('uni');
    dibujo(f,e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{f:T('f_'+f),a:nf(d.area),p:nf(d.perimetro)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="figura"]'),function(r){r.addEventListener('change',function(){ajustar(figura(),true);pintar();});});
  iniciarCopiar(ids,['figura']);pintar();
})();
