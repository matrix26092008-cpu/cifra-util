(function(){
  var ids=['nota_bachillerato','nota_prueba','materias_a_sumar','nota_1','pond_1','nota_2','pond_2','nota_3','pond_3','nota_4','pond_4'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function barra(d){
    var W=640,ml=8,mr=8,y=34,alto=34,total=d.nota_admision||1,x=ml,h,seg=[],sm=0;
    d.materias.forEach(function(m){sm+=m.producto;});
    seg=[['cx-b',d.aporte_bachillerato,T('leg_bach')],['cx-c',d.aporte_prueba,T('leg_prueba')],['cx-a',sm,T('leg_materias')]];
    var tot=d.aporte_bachillerato+d.aporte_prueba+sm||1;
    h='<svg viewBox="0 0 '+W+' 104" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    seg.forEach(function(s){
      var w=(W-ml-mr)*s[1]/tot;
      if(w<=0)return;
      h+='<rect class="'+s[0]+'" x="'+x.toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+alto+'"/>';
      if(w>46)h+='<text class="cx-txt-f" x="'+(x+w/2).toFixed(1)+'" y="'+(y+alto+20)+'" text-anchor="middle">'+fmt(s[1],2)+'</text>';
      x+=w;
    });
    h+='<text class="cx-txt-f" x="'+ml+'" y="18">'+escapar(T('graf_suma',{n:fmt(tot,2)}))+'</text>';
    $('g-partes').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(leerCampos('c-',ids));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=fmt(d.nota_admision,3)+'<small>'+T('sobre')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-acceso').textContent=fmt(d.nota_acceso,3);
    $('r-suma').textContent=fmt(d.suma_ponderadas,3)+' ('+T('n_materias',{n:fmt(d.materias_usadas,0)})+')';
    $('r-req').textContent=!d.prueba_valida?T('req_prueba'):(d.requisitos?T('req_si'):T('req_no'));
    barra(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{a:fmt(d.nota_acceso,3),n:fmt(d.nota_admision,3)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids);pintar();
})();
