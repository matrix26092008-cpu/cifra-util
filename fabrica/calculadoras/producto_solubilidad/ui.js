(function(){
  var ids=['m','n','coef','exponente','masa_molar'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'kps';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  var SUP={'0':'⁰','1':'¹','2':'²','3':'³','4':'⁴','5':'⁵','6':'⁶','7':'⁷','8':'⁸','9':'⁹','-':'⁻'};
  function dec(x,d){return _formato({maximumFractionDigits:d}).format(x);}
  function cien(x){
    if(x>=0.001&&x<10000)return _formato({maximumSignificantDigits:4}).format(x);
    var a=cientificaPs(x),c=Math.round(a[0]*1000)/1000,e=a[1];
    if(c>=10){c/=10;e+=1;}
    return dec(c,3)+' × 10'+String(e).split('').map(function(k){return SUP[k];}).join('');
  }
  function grafico(c,a){
    var W=320,H=92,x0=30,an=W-x0-110,max=Math.max(c,a);
    function barra(y,et,v){var w=max>0?v/max*an:0;return '<text class="cx-txt-f" x="0" y="'+(y+14)+'">'+et+'</text><rect class="'+(et==='[A]'?'cx-a':'cx-b')+'" x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3" stroke="var(--cx-suave)"/><text class="cx-txt" x="'+(x0+w+6).toFixed(1)+'" y="'+(y+14)+'">'+escapar(cien(v))+'</text>';}
    $('g-ps').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'+barra(8,'[A]',c)+barra(48,'[B]',a)+'</svg>';
  }
  function pintar(){
    var md=modo(),e=leerCampos('c-',ids);e.modo=md;
    $('l-coef').textContent=T(md==='kps'?'coef_kps':'coef_s');
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var sim=CFG.sim_k;
    $('r-etq').textContent=T(md==='kps'?'res_s':'res_kps');
    $('r-principal').textContent=md==='kps'?'s = '+cien(d.s)+' mol/L':sim+' = '+cien(d.kps);
    $('r-nota').textContent=T('nota_res');
    $('r-et-p').textContent=md==='kps'?'ps = −log s':'p'+sim+' = −log '+sim;
    $('r-p').textContent=dec(d.resultado,3);
    $('r-cat').textContent=cien(d.cation)+' mol/L';
    $('r-an').textContent=cien(d.anion)+' mol/L';
    $('r-gl').textContent=d.gramos_litro===null?T('sin_masa'):cien(d.gramos_litro)+' g/L';
    grafico(d.cation,d.anion);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=$('r-principal').textContent;},700);
  }
  /* Al cambiar de modo, el dato de partida pasa a ser el resultado que se estaba viendo */
  function cambiarModo(){
    var e=leerCampos('c-',ids);e.modo=modo()==='s'?'kps':'s';
    var d=detalle(e);
    if(!d.error){
      var c=e.modo==='kps'?d.s_coef:d.kps_coef,x=e.modo==='kps'?d.s_exp:d.kps_exp;
      if(x>=-80&&x<=3){$('c-coef').value=String(Number(c.toPrecision(6)));$('c-exponente').value=String(x);}
    }
    pintar();
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',cambiarModo);});
  iniciarCopiar(ids,['modo']);pintar();
})();
