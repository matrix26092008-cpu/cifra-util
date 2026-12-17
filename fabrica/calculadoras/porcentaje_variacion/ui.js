(function(){
  var ids=['valor_inicial','valor_final','parte','total','valor','porcentaje'],voz=null,PCT=CFG.pct!==undefined?CFG.pct:' %';
  ids.forEach(iniciarCampo);parametrosUrl(ids,['modo']);ids.forEach(sincronizar);
  function modo(){var r=document.querySelector('input[name="modo"]:checked');return r?r.value:'variacion';}
  function num(x,d){return fmt(x,d===undefined?2:d);}
  function pc(x){return num(x,2)+PCT;}
  function barras(filas,max){
    var W=640,H=30+filas.length*44,ml=170,mr=16,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){
      var y=14+i*44,w=Math.max(2,(W-ml-mr)*Math.max(0,f.v)/max);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text>';
      s+='<rect class="'+(f.clase||'cx-a')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/>';
      s+='<text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+escapar(f.txt)+'</text>';
    });
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var m=modo(),e=leerCampos('c-',ids);e.modo=m;
    Array.prototype.forEach.call(document.querySelectorAll('[data-modos]'),function(el){el.classList.toggle('cx-oculto',el.getAttribute('data-modos').split(' ').indexOf(m)<0);});
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var r=d.resultado;
    $('e-principal').textContent=T('res_'+m);
    if(m==='variacion'||m==='proporcion'){$('r-principal').textContent=(m==='variacion'&&r>0?'+':'')+num(r,2)+PCT;}
    else $('r-principal').textContent=num(r,2);
    if(m==='variacion'){
      $('r-nota').textContent=r>0?T('nota_sube'):(r<0?T('nota_baja'):T('nota_igual'));
      $('e-dif').textContent=T('dif_variacion');$('r-dif').textContent=(d.diferencia>0?'+':'')+num(d.diferencia,2);
      $('e-factor').textContent=T('factor_variacion');$('r-factor').textContent=num(d.factor,4);
      barras([{etq:T('b_inicial'),v:+e.valor_inicial,txt:num(+e.valor_inicial,2),clase:'cx-b'},{etq:T('b_final'),v:+e.valor_final,txt:num(+e.valor_final,2)}],Math.max(+e.valor_inicial,+e.valor_final,1e-9)*1.25);
    }else if(m==='proporcion'){
      $('r-nota').textContent=T('nota_proporcion',{p:num(+e.parte,2),t:num(+e.total,2)});
      $('e-dif').textContent=T('dif_proporcion');$('r-dif').textContent=num(d.diferencia,2);
      $('e-factor').textContent=T('factor_proporcion');$('r-factor').textContent=num(d.factor,4);
      barras([{etq:T('b_total'),v:+e.total,txt:num(+e.total,2),clase:'cx-b'},{etq:T('b_parte'),v:+e.parte,txt:num(+e.parte,2)}],Math.max(+e.total,+e.parte,1e-9)*1.25);
    }else if(m==='aplicar'){
      $('r-nota').textContent=T('nota_aplicar',{p:num(+e.porcentaje,2),v:num(+e.valor,2)});
      $('e-dif').textContent=T('dif_aplicar');$('r-dif').textContent=(d.diferencia>0?'+':'')+num(d.diferencia,2);
      $('e-factor').textContent=T('factor_aplicar');$('r-factor').textContent=num(d.factor,4);
      barras([{etq:T('b_inicial'),v:+e.valor,txt:num(+e.valor,2),clase:'cx-b'},{etq:T('b_final'),v:r,txt:num(r,2)}],Math.max(+e.valor,r,1e-9)*1.25);
    }else{
      $('r-nota').textContent=T('nota_parte',{p:num(+e.porcentaje,2),t:num(+e.total,2)});
      $('e-dif').textContent=T('dif_parte');$('r-dif').textContent=num(d.diferencia,2);
      $('e-factor').textContent=T('factor_parte');$('r-factor').textContent=num(d.factor,4);
      barras([{etq:T('b_total'),v:+e.total,txt:num(+e.total,2),clase:'cx-b'},{etq:T('b_parte'),v:r,txt:num(r,2)}],Math.max(+e.total,r,1e-9)*1.25);
    }
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz_'+m,{r:m==='variacion'||m==='proporcion'?pc(r):num(r,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['modo']);pintar();
})();
