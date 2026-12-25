(function(){
  var ids=['peso','altura','grasa','edad'],voz=null,cm=CFG.cm_por_unidad||1,kg=CFG.kg_por_unidad||1;
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ids.forEach(sincronizar);
  function barra(a,b,na,nb){
    var W=640,H=84,ml=2,an=W-4,t=a+b,xa=an*a/t;
    $('g-comp').innerHTML='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<rect class="cx-a" x="'+ml+'" y="8" width="'+Math.max(0,xa-2).toFixed(1)+'" height="34" rx="3"/>'
      +'<rect class="cx-b" x="'+(ml+xa).toFixed(1)+'" y="8" width="'+Math.max(0,an-xa).toFixed(1)+'" height="34" rx="3"/>'
      +'<text class="cx-txt-f" x="'+ml+'" y="66">'+escapar(na)+'</text><text class="cx-txt-f" x="'+(W-2)+'" y="66" text-anchor="end">'+escapar(nb)+'</text></svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);
    if(e.peso!=='')e.peso=Number(e.peso)*kg;
    if(e.altura!=='')e.altura=Number(e.altura)*cm;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var u=T('uni_peso'),m=fmt(d.masa_magra/kg,1)+' '+u,g=fmt(d.masa_grasa/kg,1)+' '+u,i=fmt(d.ffmi,1),n=fmt(d.ffmi_normalizado,1);
    $('r-cifra').textContent=i;
    $('r-norm').textContent=n;
    $('r-magra').textContent=m;
    $('r-mgrasa').textContent=g;
    barra(d.masa_magra,d.masa_grasa,T('leyenda_magra')+' '+m,T('leyenda_grasa')+' '+g);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{i:i,n:n});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
