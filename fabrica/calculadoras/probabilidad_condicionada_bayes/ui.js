(function(){
  var ids=['pa','pba','pbna'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);ids.forEach(sincronizar);
  function n(v){return v>0&&v<1e-4?_formato({maximumSignificantDigits:3}).format(v):_formato({maximumFractionDigits:4}).format(v);}
  function pc(v){return _formato({style:'percent',maximumFractionDigits:2}).format(v);}
  function arbol(e,d){
    var W=320,H=240,pa=+e.pa,pba=+e.pba,pbna=+e.pbna;
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    function linea(x1,y1,x2,y2,on){h+='<line x1="'+x1+'" y1="'+y1+'" x2="'+x2+'" y2="'+y2+'" style="stroke:var('+(on?'--cx-acento':'--cx-linea')+');stroke-width:'+(on?2.5:1.5)+'"/>';}
    function txt(x,y,s,clase,anc){h+='<text class="'+(clase||'cx-txt')+'" x="'+x+'" y="'+y+'" text-anchor="'+(anc||'middle')+'">'+escapar(s)+'</text>';}
    linea(10,120,90,60,true);linea(10,120,90,180,true);
    linea(112,60,200,30,true);linea(112,60,200,90,false);linea(112,180,200,150,true);linea(112,180,200,210,false);
    txt(44,80,n(pa));txt(44,172,n(1-pa));
    txt(152,34,n(pba));txt(152,92,n(1-pba));txt(152,154,n(pbna));txt(152,212,n(1-pbna));
    txt(101,65,'A','cx-txt-f');txt(101,185,'A\u0304','cx-txt-f');
    [['B',34,d.p_a_y_b],['B\u0304',94,d.p_a_y_no_b],['B',154,d.p_no_a_y_b],['B\u0304',214,d.p_no_a_y_no_b]].forEach(function(q){
      txt(212,q[1],q[0],'cx-txt-f');txt(W-4,q[1],n(q[2]),'cx-txt','end');});
    $('g-arbol').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var R=n(d.resultado);
    $('r-principal').textContent=R;
    $('r-nota').textContent=T('nota',{r:R,pc:pc(d.resultado)});
    $('r-pb').textContent=n(d.p_b);$('r-ab').textContent=n(d.p_a_y_b);$('r-noa').textContent=n(d.p_no_a_dado_b);
    $('r-anb').textContent=d.p_a_dado_no_b===null?T('no_existe'):n(d.p_a_dado_no_b);
    arbol(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('nota',{r:R,pc:pc(d.resultado)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
