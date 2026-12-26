(function(){
  var ids=['magnitud','valor','de','a'],voz=null,EJ=CFG.ejemplo||{"magnitud":"actividad","valor":1,"de":"mCi","a":"MBq"};
  function llenar(sel,lista,pref,v){var h='';lista.forEach(function(u){h+='<option value="'+u+'">'+escapar(T(pref+u))+'</option>';});sel.innerHTML=h;sel.value=v;}
  /* al cambiar de magnitud se ofrecen solo sus unidades */
  function unidades(m,de,a){var l=Object.keys(MAGNITUDES[m]),p=CFG.pares[m];llenar($('c-de'),l,'u_',de||p[0]);llenar($('c-a'),l,'u_',a||p[1]);}
  llenar($('c-magnitud'),Object.keys(MAGNITUDES),'m_',EJ.magnitud);unidades(EJ.magnitud,EJ.de,EJ.a);$('c-valor').value=EJ.valor;
  parametrosUrl(['magnitud']);
  if(!MAGNITUDES.hasOwnProperty($('c-magnitud').value))$('c-magnitud').value=EJ.magnitud;
  if($('c-magnitud').value!==EJ.magnitud)unidades($('c-magnitud').value);
  parametrosUrl(['valor','de','a']);
  (function(){var p=CFG.pares[$('c-magnitud').value];if(!$('c-de').value)$('c-de').value=p[0];if(!$('c-a').value)$('c-a').value=p[1];})();
  function rango(){var c=conf('valor_'+$('c-de').value),n=$('c-valor'),s=$('s-valor');n.removeAttribute('min');n.step='any';if(c.rmax!==undefined){s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango;}sincronizar('valor');}
  function nf(v){var a=Math.abs(v);if(a!==0&&(a>=1e15||a<1e-6))return _formato({notation:'scientific',maximumSignificantDigits:7}).format(v);
    return _formato(a>=1?{maximumFractionDigits:a>=1000?2:4}:{maximumSignificantDigits:6}).format(v);}
  function lab(x){var a=Math.abs(x);if(a!==0&&(a<1e-3||a>=1e9))return _formato({notation:'scientific',maximumSignificantDigits:3}).format(x);return a>=1e5?corto(x):_formato({maximumFractionDigits:3}).format(x);}
  /* dos reglas paralelas: la misma cantidad física en la unidad de origen (arriba) y en la de destino (abajo) */
  function regla(base,u1,u2,FACTOR){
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
    var v=Number(e.valor),f=MAGNITUDES[e.magnitud];
    var ori=nf(v)+' '+T('s_'+e.de),des=nf(r.resultado)+' '+T('s_'+e.a);
    $('r-principal').innerHTML=nf(r.resultado)+'<small>'+escapar(T('s_'+e.a))+'</small>';
    $('r-nota').textContent=ori+' = '+des;
    $('r-todas').innerHTML=Object.keys(MAGNITUDES[e.magnitud]).map(function(u){return '<li><span>'+escapar(T('u_'+u))+'</span><b>'+escapar(nf(r[u])+' '+T('s_'+u))+'</b></li>';}).join('');
    $('g-regla').innerHTML=regla(v*f[e.de],e.de,e.a,f);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:ori,r:des});},700);
  }
  ligarCampo('valor',pintar);
  $('c-magnitud').addEventListener('change',function(){unidades($('c-magnitud').value);rango();pintar();});
  escuchar('c-',['de','a'],function(){rango();pintar();});
  $('c-invertir').addEventListener('click',function(){var a=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=a;rango();pintar();});
  iniciarCopiar(ids);rango();pintar();
})();
