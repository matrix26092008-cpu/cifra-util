(function(){
  var ids=['s','d','p','t'],voz=null;
  var VE={masa:['s','t'],volumen:['s','t'],disolvente:['s','d'],soluto_masa:['p','t'],soluto_vol:['p','t']};
  function num(x){var a=Math.abs(x);return _formato(a>=1e9||(a<1e-4&&a>0)?{notation:'scientific',maximumSignificantDigits:5}:{maximumSignificantDigits:6}).format(x);}
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'masa';}
  ids.forEach(iniciarCampo);
  parametrosUrl(ids,['modo']);
  function esVol(m){return m==='volumen'||m==='soluto_vol';}
  function ajustar(){
    var m=modo(),v=esVol(m);
    ids.forEach(function(k){$('f-'+k).classList.toggle('cx-oculto',VE[m].indexOf(k)<0);sincronizar(k);});
    $('l-s').textContent=T(v?'s_vol':'s');$('l-t').textContent=T(v?'t_vol':'t');
    $('s-s').setAttribute('aria-label',T(v?'s_vol':'s'));$('s-t').setAttribute('aria-label',T(v?'t_vol':'t'));
  }
  ajustar();
  function grafico(pc){
    var a=280*pc/100;
    $('g-pct').innerHTML='<svg viewBox="0 0 320 64" role="img" aria-label="'+escapar(T('graf_titulo'))+'">'
      +'<rect x="20" y="10" width="280" height="24" fill="none" stroke="currentColor" opacity=".4"/>'
      +'<rect class="cx-a" x="20" y="10" width="'+a.toFixed(1)+'" height="24"/>'
      +'<text class="cx-txt" x="20" y="52">'+escapar(T('graf_soluto')+' '+num(pc)+' %')+'</text>'
      +'<text class="cx-txt" x="300" y="52" text-anchor="end">'+escapar(T('graf_resto')+' '+num(100-pc)+' %')+'</text></svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var v=esVol(m),u=v?' mL':' g',inv=m.indexOf('soluto')===0;
    var etq=inv?(v?'r_soluto_vol':'r_soluto_masa'):(v?'r_pct_vol':'r_pct_masa');
    var principal=inv?num(d.soluto)+u:num(d.pct)+' %';
    $('r-etq').textContent=T(etq);$('r-principal').textContent=principal;
    $('r-nota').textContent=T('nota_'+m);
    $('e-soluto').textContent=T(v?'r_soluto_vol':'r_soluto_masa');$('r-soluto').textContent=num(d.soluto)+u;
    $('li-resto').classList.toggle('cx-oculto',v);
    if(!v)$('r-resto').textContent=num(d.resto)+u;
    $('e-total').textContent=T(v?'r_total_vol':'r_total_masa');$('r-total').textContent=num(d.total)+u;
    $('e-pct').textContent=T(v?'r_pct_vol':'r_pct_masa');$('r-pct').textContent=num(d.pct)+' %';
    $('r-formula').textContent=T(v?'formula_vol':'formula_masa');
    grafico(d.pct);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T(etq)+': '+principal+'.';},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();pintar();});});
  iniciarCopiar(ids,['modo']);pintar();
})();
