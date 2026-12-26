(function(){
  var ids=['numerador','entero','parte','denominador'],voz=null;
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'impropia';}
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function visibilidad(m){$('b-numerador').classList.toggle('cx-oculto',m!=='impropia');$('b-entero').classList.toggle('cx-oculto',m!=='mixto');$('b-parte').classList.toggle('cx-oculto',m!=='mixto');}
  function frac(n,d){return fmt(n,0)+'/'+fmt(d,0);}
  function mixto(e,r,d){if(r===0)return fmt(e,0);if(e===0)return frac(r,d);return T('fmt_mixto',{e:fmt(e,0),f:frac(r,d)});}
  function decimal(d){var f=_formato({maximumFractionDigits:4}),exacto=(d.numerador_impropio*10000)%d.denominador===0;return (exacto?'':'≈ ')+f.format(d.decimal);}
  /* una barra por unidad, partida en tantas partes como diga el denominador (hasta 24); como mucho 6 barras */
  function partes(d){
    var W=640,den=d.denominador,total=d.entero+(d.resto>0?1:0),cuenta=Math.max(1,Math.min(total,6)),ml=8,L=W-16,h=12+cuenta*34+(total>6?20:0),s='<svg viewBox="0 0 '+W+' '+h+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">',i,k,y,llenas,x;
    for(i=0;i<cuenta;i++){
      y=8+i*34;llenas=(i<d.entero)?den:d.resto;
      if(den<=24){
        for(k=0;k<den;k++){x=ml+L*k/den;s+='<rect class="'+(k<llenas?'cx-a':'')+'"'+(k<llenas?'':' fill="none"')+' stroke="var(--cx-suave)" x="'+(x+1).toFixed(1)+'" y="'+y+'" width="'+Math.max(1,L/den-2).toFixed(1)+'" height="22" rx="3"/>';}
      }else{
        if(llenas>0)s+='<rect class="cx-a" x="'+ml+'" y="'+y+'" width="'+(L*llenas/den).toFixed(1)+'" height="22" rx="4"/>';
        s+='<rect fill="none" stroke="var(--cx-suave)" x="'+ml+'" y="'+y+'" width="'+L+'" height="22" rx="4"/>';
      }
    }
    if(total>6)s+='<text class="cx-txt" x="'+ml+'" y="'+(h-4)+'">'+escapar(T('mas_barras',{n:fmt(total,0)}))+'</text>';
    $('g-partes').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;visibilidad(m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var mx=mixto(d.entero,d.resto,d.denominador),imp=frac(d.numerador_impropio,d.denominador),nota,principal;
    if(m==='impropia'){
      principal=mx;
      nota=T(d.es_impropia?'nota_impropia':'nota_propia',{n:fmt(d.numerador_impropio,0),d:fmt(d.denominador,0),e:fmt(d.entero,0),r:fmt(d.resto,0)});
      $('r-etq').textContent=T(!d.es_impropia?'res_propia':(d.es_entero?'res_natural':'res_mixto'));
    }else{
      principal=imp;
      nota=T('nota_mixto',{e:fmt(d.entero,0),d:fmt(d.denominador,0),p:fmt(d.resto,0),n:fmt(d.numerador_impropio,0)});
      $('r-etq').textContent=T(d.es_impropia?'res_impropia':'res_propia');
    }
    $('r-principal').textContent=principal;
    $('r-nota').textContent=nota;
    $('r-1').textContent=fmt(d.entero,0);
    $('r-2').textContent=fmt(d.resto,0);
    $('r-3').textContent=imp;
    $('r-4').textContent=(d.resto>0&&d.mcd>1)?mixto(d.entero,d.resto_reducido,d.denominador_reducido):T('sin_reducir');
    $('r-5').textContent=decimal(d);
    partes(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:m==='impropia'?imp:mx,b:principal});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
