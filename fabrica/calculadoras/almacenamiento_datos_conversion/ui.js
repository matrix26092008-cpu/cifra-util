(function(){
  var ids=['valor','de','a'],voz=null,EJ=CFG.ejemplo||{"valor": 1, "de": "TB", "a": "GiB"};
  function llenar(sel,v){var h='';ORDEN.forEach(function(u){h+='<option value="'+u+'">'+escapar(T('u_'+u))+'</option>';});sel.innerHTML=h;sel.value=v;}
  llenar($('c-de'),EJ.de);llenar($('c-a'),EJ.a);$('c-valor').value=EJ.valor;
  parametrosUrl(ids);
  if(ORDEN.indexOf($('c-de').value)<0)$('c-de').value=EJ.de;
  if(ORDEN.indexOf($('c-a').value)<0)$('c-a').value=EJ.a;
  function alternar(){}
  function rango(){var c=conf('valor_'+$('c-de').value),n=$('c-valor'),s=$('s-valor');n.min=0;n.step='any';if(c.rmax!==undefined){s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango;}sincronizar('valor');}
  alternar();rango();
  function nf(v){var a=Math.abs(v);if(a!==0&&(a>=1e15||a<1e-6))return _formato({notation:'scientific',maximumSignificantDigits:7}).format(v);
    return _formato(a>=1?{maximumFractionDigits:a>=1000?2:4}:{maximumSignificantDigits:6}).format(v);}
  function lab(x){var a=Math.abs(x);if(a!==0&&(a<1e-3||a>=1e9))return _formato({notation:'scientific',maximumSignificantDigits:3}).format(x);return a>=1e5?corto(x):_formato({maximumFractionDigits:3}).format(x);}
  /* cuánto mayor es cada prefijo binario que el decimal del mismo escalón; se resalta el de las unidades elegidas */
  var PARES=[['KiB','kB'],['MiB','MB'],['GiB','GB'],['TiB','TB']];
  function barras(u1,u2){
    var W=640,ml=96,mr=70,fila=34,H=PARES.length*fila+8,L=W-ml-mr,h='';
    PARES.forEach(function(p,i){
      var d=(FACTOR[p[0]]/FACTOR[p[1]]-1)*100,y=6+i*fila,el=p.indexOf(u1)>=0||p.indexOf(u2)>=0,w=d/10*L;
      h+='<text class="'+(el?'cx-txt-f':'cx-txt')+'" x="'+(ml-10)+'" y="'+(y+16)+'" text-anchor="end">'+escapar(T('s_'+p[0])+' / '+T('s_'+p[1]))+'</text>';
      h+='<rect class="'+(el?'cx-a':'cx-b')+'" x="'+ml+'" y="'+(y+2)+'" width="'+w.toFixed(1)+'" height="20" rx="3"/>';
      h+='<text class="'+(el?'cx-txt-f':'cx-txt')+'" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+16)+'">+'+escapar(T('pct',{v:fmt(d,2)}))+'</text>';
    });
    return '<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),r=detalle(e);
    if(r.error){mostrarError(r.error);return;}
    mostrarError('');
    var v=Number(e.valor);
    var ori=nf(v)+' '+T('s_'+e.de),des=nf(r.resultado)+' '+T('s_'+e.a);
    $('r-principal').innerHTML=nf(r.resultado)+'<small>'+escapar(T('s_'+e.a))+'</small>';
    $('r-nota').textContent=ori+' = '+des;
    $('r-todas').innerHTML=ORDEN.map(function(u){return '<li><span>'+escapar(T('u_'+u))+'</span><b>'+escapar(nf(r[u])+' '+T('s_'+u))+'</b></li>';}).join('');
    $('g-regla').innerHTML=barras(e.de,e.a);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:ori,r:des});},700);
  }
  ligarCampo('valor',pintar);
  escuchar('c-',['de','a'],function(){alternar();rango();pintar();});
  $('c-invertir').addEventListener('click',function(){var a=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=a;alternar();rango();pintar();});
  iniciarCopiar(ids);pintar();
})();
