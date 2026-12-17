(function(){
  var campos=['personas','consumo_m3','dias'],ids=campos.concat(['comunidad']),voz=null;
  campos.forEach(iniciarCampo);parametrosUrl(ids);campos.forEach(sincronizar);
  if(!REF.hasOwnProperty($('c-comunidad').value))$('c-comunidad').value='nacional';
  function pintarTabla(sel){
    var ks=Object.keys(REF).filter(function(k){return k!=='nacional';}).sort(function(a,b){return REF[b]-REF[a];});
    ks.unshift('nacional');
    $('r-tabla').innerHTML=ks.map(function(k){return '<tr><td>'+(k===sel?'<strong>'+escapar(T('r_'+k))+' ◀</strong>':escapar(T('r_'+k)))+'</td><td class="n">'+fmt(REF[k],0)+'</td></tr>';}).join('');
  }
  function barras(d,c){
    var filas=[{etq:T('graf_hogar'),v:d.litros_persona_dia,clase:'cx-a'},{etq:T('r_'+c),v:d.referencia,clase:'cx-b'}];
    if(c!=='nacional')filas.push({etq:T('r_nacional'),v:d.referencia_nacional,clase:'cx-b'});
    var max=Math.max.apply(null,filas.map(function(f){return f.v;}))*1.3,W=640,fila=44,H=filas.length*fila+10,ml=150,mr=90,
      s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(f,i){var y=6+i*fila,w=Math.max(2,(W-ml-mr)*f.v/max);
      s+='<text class="cx-txt-f" x="'+(ml-10)+'" y="'+(y+18)+'" text-anchor="end">'+escapar(f.etq)+'</text><rect class="'+f.clase+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w+6).toFixed(1)+'" y="'+(y+18)+'">'+fmt(f.v,0)+' l</text>';});
    $('g-barras').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var c=e.comunidad,dif=d.diferencia_litros,p=d.diferencia_pct;
    $('r-litros').innerHTML=fmt(d.litros_persona_dia,0)+'<small> '+escapar(T('uni_lpd'))+'</small>';
    $('r-nota').textContent=Math.abs(p)<0.5?T('nota_igual'):(dif>0?T('nota_mas',{p:fmt(Math.abs(p),0)}):T('nota_menos',{p:fmt(Math.abs(p),0)}));
    $('r-ref').textContent=fmt(d.referencia,0)+' '+T('uni_lpd');
    $('r-nac').textContent=fmt(d.referencia_nacional,0)+' '+T('uni_lpd');
    $('r-dif').textContent=(dif>0?'+':(dif<0?'−':''))+fmt(Math.abs(dif),0)+' l ('+(p>0?'+':(p<0?'−':''))+fmt(Math.abs(p),1)+' %)';
    $('r-m3-hogar').textContent=fmt(d.m3_anio_hogar,0)+' m³';
    $('r-m3-ref').textContent=fmt(d.m3_anio_referencia,0)+' m³';
    barras(d,c);pintarTabla(c);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{l:fmt(d.litros_persona_dia,0),r:fmt(d.referencia,0)});},700);
  }
  campos.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',['comunidad'],pintar);
  iniciarCopiar(ids);pintar();
})();
