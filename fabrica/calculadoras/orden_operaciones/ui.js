(function(){
  var ids=['expr'],voz=null,EJ='3 + 4 × (2 + 1)^2',ingles=String(CFG.locale).indexOf('en')===0;
  parametrosUrl(ids,[]);
  if($('c-expr').value==='')$('c-expr').value=ingles?EJ:EJ.replace('×',T('por'));
  function num(v){return _formato({maximumFractionDigits:8}).format(v);}
  function sim(op){return op==='*'?T('por'):op==='/'?T('entre'):op==='-'?'−':op;}
  function numero(t,i){var v=t[i],s=escapar(num(v));return (v<0&&(i>0||t[i+1]==='^'))?'('+s+')':s;}
  function expresion(t){
    var h='',i,x;
    for(i=0;i<t.length;i++){
      x=t[i];
      if(typeof x==='number')h+=numero(t,i);
      else if(x==='^'){if(typeof t[i+1]==='number'&&t[i+2]!=='^'){h+='<sup>'+escapar(num(t[i+1]))+'</sup>';i++;}else h+=' ^ ';}
      else if(x==='('||x===')')h+=x;
      else if(x==='neg')h+='−';
      else h+=' '+escapar(sim(x))+' ';
    }
    return h;
  }
  function operacion(p){
    var a=p.a<0?'('+escapar(num(p.a))+')':escapar(num(p.a)),b=escapar(num(p.b));
    if(p.op==='^')return a+'<sup>'+b+'</sup> = '+escapar(num(p.r));
    if(p.b<0)b='('+b+')';
    return a+' '+escapar(sim(p.op))+' '+b+' = '+escapar(num(p.r));
  }
  function tipo(p){return T(p.op==='^'?'t_pot':(p.op==='*'||p.op==='/')?'t_prod':'t_suma')+(p.parentesis?' '+T('t_par'):'');}
  function pintar(){
    var s=$('c-expr').value;
    /* En inglés la coma no es decimal; en los demás idiomas un punto seguido de tres cifras se confunde con el de millares. */
    if(ingles&&s.indexOf(',')>=0){mostrarError('coma');return;}
    if(!ingles&&/(^|[^\d.,])[1-9]\d{0,2}\.\d{3}(?!\d)/.test(s)){mostrarError('miles');return;}
    var d=detalle({expr:s});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent=num(d.resultado);
    $('r-nota').innerHTML=expresion(d.original)+' = '+escapar(num(d.resultado));
    $('r-pasos').innerHTML=d.lista.length?d.lista.map(function(p){
      return '<li style="margin:0 0 .7rem"><span class="cx-ayuda">'+escapar(tipo(p))+'</span><br><strong>'+operacion(p)+'</strong>'+(p.queda.length>1?'<br>'+expresion(p.queda):'')+'</li>';
    }).join(''):'<li>'+escapar(T('sin_pasos'))+'</li>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('res')+': '+num(d.resultado);},700);
  }
  $('c-expr').addEventListener('input',pintar);
  iniciarCopiar(ids,[]);pintar();
})();
