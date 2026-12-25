(function(){
  var ids=['datos_a','datos_b'],voz=null,EJ=['2; 4; 4; 4; 5; 5; 7; 9','48; 49; 50; 51; 52'],loc=String(CFG.locale),ingles=loc.indexOf('en')===0;
  /* La calculadora en inglés arranca con la desviación muestral; las demás, con la poblacional. */
  if(ingles)document.querySelector('input[name="tipo"][value="muestral"]').checked=true;
  parametrosUrl(ids,['tipo']);
  ids.forEach(function(k,i){if($('c-'+k).value==='')$('c-'+k).value=ingles?EJ[i].replace(/;/g,','):EJ[i];});
  /* En inglés la coma separa datos y el punto es el decimal; en los demás idiomas la coma (o el punto) es el decimal. */
  function leer(t){
    var p=String(t).split(ingles?/[\s;,]+/:/[\s;]+/).filter(function(s){return s!=='';}),out=[],i,s;
    for(i=0;i<p.length;i++){
      s=p[i];if(!/^[-+]?(\d+([.,]\d*)?|[.,]\d+)$/.test(s))return null;
      out.push(parseFloat(s.replace(',','.')));
    }
    return out;
  }
  function num(x){return _formato({maximumFractionDigits:4}).format(x);}
  function por(x){return _formato({style:'percent',maximumFractionDigits:2}).format(x/100);}
  function tipo(){var r=document.querySelector('input[name="tipo"]:checked');return r?r.value:'poblacional';}
  function barras(d){
    var W=640,H=92,ml=28,mr=110,tope=Math.max(d.cv_a,d.cv_b)||1,h;
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [['A',d.cv_a,'cx-a'],['B',d.cv_b,'cx-c']].forEach(function(f,i){
      var y=8+i*42,w=(W-ml-mr)*f[1]/tope;
      h+='<text class="cx-txt-f" x="4" y="'+(y+21)+'">'+f[0]+'</text><rect class="'+f[2]+'" x="'+ml+'" y="'+y+'" width="'+Math.max(1,w).toFixed(1)+'" height="30"/>';
      h+='<text class="cx-txt-f" x="'+(ml+Math.max(1,w)+8).toFixed(1)+'" y="'+(y+21)+'">'+escapar(por(f[1]))+'</text>';
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var A=leer($('c-datos_a').value),B=leer($('c-datos_b').value);
    if(A===null||B===null){mostrarError('formato');return;}
    var d=detalle({datos_a:A,datos_b:B,tipo:tipo()});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').textContent='A: '+por(d.cv_a)+' · B: '+por(d.cv_b);
    $('r-nota').textContent=T(['mas_igual','mas_a','mas_b'][d.mas_disperso]);
    ['a','b'].forEach(function(s){
      $('r-n_'+s).textContent=fmt(d['n_'+s],0);$('r-media_'+s).textContent=num(d['media_'+s]);
      $('r-desviacion_'+s).textContent=num(d['desviacion_'+s]);$('r-cv_'+s).textContent=por(d['cv_'+s]);
    });
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:por(d.cv_a),b:por(d.cv_b)});},700);
  }
  escuchar('c-',ids,pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="tipo"]'),function(x){x.addEventListener('change',pintar);});
  iniciarCopiar(ids,['tipo']);pintar();
})();
