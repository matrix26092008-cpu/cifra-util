(function(){
  var ids=['valor','libras','de','a'],voz=null,EJ=CFG.ejemplo||{"valor": 70, "de": "kg", "a": "lb"};
  function llenar(sel,v){var h='';ORDEN.forEach(function(u){h+='<option value="'+u+'">'+escapar(T('u_'+u))+'</option>';});sel.innerHTML=h;sel.value=v;}
  llenar($('c-de'),EJ.de);llenar($('c-a'),EJ.a);$('c-valor').value=EJ.valor;if(EJ.libras!==undefined)$('c-libras').value=EJ.libras;
  parametrosUrl(ids);
  if(ORDEN.indexOf($('c-de').value)<0)$('c-de').value=EJ.de;
  if(ORDEN.indexOf($('c-a').value)<0)$('c-a').value=EJ.a;
  function alternar(){$('campo-libras').classList.toggle('cx-oculto',$('c-de').value!=='st');}
  function rango(){var c=conf('valor_'+$('c-de').value),n=$('c-valor'),s=$('s-valor');n.min=0;n.step='any';if(c.rmax!==undefined){s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango;}sincronizar('valor');}
  alternar();rango();
  function nf(v){var a=Math.abs(v),d=a>=1000?2:(a>=1?4:6);return _formato({maximumFractionDigits:d}).format(v);}
  function lab(x){return _formato({maximumFractionDigits:3}).format(x);}
  /* stones enteros y libras sueltas, con una cifra decimal; si las libras redondean a 14 se pasa un stone */
  function stlb(r){var s=r.st_enteras,l=Math.round(r.st_libras*10)/10;if(l>=14){s+=1;l=0;}return nf(s)+' st '+_formato({maximumFractionDigits:1}).format(l)+' lb';}
  /* dos reglas paralelas: la misma cantidad física en la unidad de origen (arriba) y en la de destino (abajo) */
  function regla(base,u1,u2){
    var W=640,ml=34,mr=34,L=W-ml-mr,f1=FACTOR[u1],f2=FACTOR[u2],e1=escala(Math.max(base/f1*1.25,1)),tp=e1.tope,TT=tp*f1,tp2=TT/f2,p2=escala(tp2).paso,h='',k,x;
    function X(b){return ml+Math.min(1,b/TT)*L;}
    h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="44" y2="44"/><line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="88" y2="88"/>';
    for(k=0;k*e1.paso<=tp+1e-9;k++){x=X(k*e1.paso*f1);h+='<line class="cx-eje" x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="38" y2="44"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="31" text-anchor="middle">'+lab(k*e1.paso)+'</text>';}
    for(k=0;k*p2<=tp2+1e-9;k++){x=X(k*p2*f2);h+='<line class="cx-eje" x1="'+x.toFixed(1)+'" x2="'+x.toFixed(1)+'" y1="88" y2="94"/><text class="cx-txt" x="'+x.toFixed(1)+'" y="108" text-anchor="middle">'+lab(k*p2)+'</text>';}
    x=X(base);
    h+='<rect class="cx-a" x="'+(x-1.5).toFixed(1)+'" y="44" width="3" height="44"/><circle class="cx-a" cx="'+x.toFixed(1)+'" cy="44" r="5"/><circle class="cx-a" cx="'+x.toFixed(1)+'" cy="88" r="5"/>';
    h+='<text class="cx-txt-f" x="'+ml+'" y="14">'+escapar(T('s_'+u1))+'</text><text class="cx-txt-f" x="'+ml+'" y="128">'+escapar(T('s_'+u2))+'</text>';
    return '<svg viewBox="0 0 '+W+' 136" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),r=detalle(e);
    if(r.error){mostrarError(r.error);return;}
    mostrarError('');
    var v=Number(e.valor);var lib=e.de==='st'&&e.libras!==''?Number(e.libras):0;
    var ori=(e.de==='st'&&lib>0?nf(v)+' st '+nf(lib)+' lb':nf(v)+' '+T('s_'+e.de)),des=nf(r.resultado)+' '+T('s_'+e.a);
    $('r-principal').innerHTML=nf(r.resultado)+'<small>'+escapar(T('s_'+e.a))+'</small>';
    $('r-nota').textContent=ori+' = '+des;
    $('r-todas').innerHTML=ORDEN.map(function(u){return '<li><span>'+escapar(T('u_'+u))+'</span><b>'+escapar(nf(r[u])+' '+T('s_'+u))+'</b></li>';}).join('')+'<li><span>'+escapar(T('st_lb'))+'</span><b>'+escapar(stlb(r))+'</b></li>';
    $('g-regla').innerHTML=regla(r.kg,e.de,e.a);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:ori,r:des});},700);
  }
  ligarCampo('valor',pintar);ligarCampo('libras',pintar);
  escuchar('c-',['de','a'],function(){alternar();rango();pintar();});
  $('c-invertir').addEventListener('click',function(){var a=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=a;alternar();rango();pintar();});
  iniciarCopiar(ids);pintar();
})();
