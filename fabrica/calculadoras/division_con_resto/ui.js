(function(){
  var ids=['dividendo','divisor'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function ent(x){return fmt(x,0);}
  function barra(d,a,b){
    var W=400,ml=6,an=388,s='<svg viewBox="0 0 '+W+' 86" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    var total=Math.max(a,1),wg=an*b/total,wc=an*(b*d.cociente)/total,i;
    s+='<rect x="'+ml+'" y="20" width="'+an+'" height="30" fill="none" stroke="var(--cx-suave)"/>';
    if(wc>0)s+='<rect class="cx-a" x="'+ml+'" y="20" width="'+wc.toFixed(2)+'" height="30"/>';
    if(d.cociente<=40)for(i=1;i<=d.cociente;i++){var x=(ml+wg*i).toFixed(2);s+='<line x1="'+x+'" x2="'+x+'" y1="14" y2="56" stroke="var(--cx-suave)" stroke-width="1.5"/>';}
    if(d.resto>0)s+='<rect class="cx-b" x="'+(ml+wc).toFixed(2)+'" y="20" width="'+(an-wc).toFixed(2)+'" height="30"/>';
    s+='<text class="cx-txt-f" x="'+ml+'" y="76">'+escapar(T('leyenda_grupos',{q:ent(d.cociente),b:ent(b)}))+'</text>';
    s+='<text class="cx-txt-f" x="'+(ml+an)+'" y="76" text-anchor="end">'+escapar(T('leyenda_resto',{r:ent(d.resto)}))+'</text>';
    $('g-barra').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var a=+e.dividendo,b=+e.divisor,v={a:ent(a),b:ent(b),q:ent(d.cociente),r:ent(d.resto)};
    $('r-principal').textContent=T('principal',v);
    $('r-nota').textContent=T(d.exacta?'nota_exacta':'nota',v);
    $('r-cociente').textContent=ent(d.cociente);$('r-resto').textContent=ent(d.resto);
    $('r-comprobacion').textContent=ent(b)+' × '+ent(d.cociente)+' + '+ent(d.resto)+' = '+ent(d.comprobacion);
    $('r-decimal').textContent=(d.decimal_exacto?'':'≈ ')+_formato({maximumFractionDigits:6}).format(d.decimal);
    barra(d,a,b);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',v);},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
