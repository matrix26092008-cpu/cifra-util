(function(){
  var ids=['volumen_ml','graduacion','bebidas'],voz=null,REG=CFG.region||'es',OZ=CFG.vol_oz?29.5735295625:1,CON_SEXO=CFG.sexo!==false;
  function Tx(k,d){return (I18N.t&&I18N.t[k]!==undefined)?I18N.t[k]:d;}
  var UNI=Tx('uni_ube','UBE');
  if(CFG.vol_oz){$('c-volumen_ml').parentNode.querySelector('.cx-uni').textContent=CFG.vol_oz;}
  if(CFG.ejemplos){var ops=$('c-ejemplo_bebida').options;CFG.ejemplos.forEach(function(p,i){if(ops[i+1])ops[i+1].value=p[0]+'|'+p[1];});}
  if(!CON_SEXO){var fs=document.querySelector('input[name="sexo"]').closest('fieldset');if(fs)fs.parentNode.removeChild(fs);}
  ids.forEach(iniciarCampo);parametrosUrl(ids,CON_SEXO?['sexo']:[]);ids.forEach(sincronizar);
  function sexo(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'hombre';}
  function barras(d){
    var W=640,fila=34,ml=10,mr=96,filas=[{k:'tu',g:d.gramos,c:d.supera_limite?'cx-c':'cx-a',t:T('b_tu')},{k:'lim',g:d.limite_g,c:'cx-b',t:T('b_limite')}];
    if(d.episodio_g)filas.push({k:'epi',g:d.episodio_g,c:'cx-b',t:T('b_episodio')});
    var max=Math.max(d.gramos,d.limite_g,d.episodio_g||0),H=filas.length*fila*1.7+6,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(r,k){
      var y=k*fila*1.7+4,w=Math.max(2,(W-ml-mr)*r.g/max);
      h+='<text class="cx-txt" x="'+ml+'" y="'+(y+11)+'">'+escapar(r.t)+'</text><rect class="'+r.c+'" x="'+ml+'" y="'+(y+16)+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+30)+'">'+fmt(r.g,1)+' g</text>';
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.sexo=sexo();e.region=REG;e.volumen_ml=e.volumen_ml===''?'':e.volumen_ml*OZ;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-ube').innerHTML=fmt(d.ube,1)+'<small>'+escapar(UNI)+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-gramos').textContent=fmt(d.gramos,1)+' g';
    $('r-etanol').textContent=CFG.vol_oz?fmt(d.etanol_ml/OZ,2)+' '+CFG.vol_oz:fmt(d.etanol_ml,1)+' ml';
    $('r-por-bebida').textContent=fmt(d.ube_bebida,2)+' '+UNI+' · '+fmt(d.gramos_bebida,1)+' g';
    $('r-limite').textContent=fmt(d.limite_g,0)+' g · '+fmt(d.limite_ube,0)+' '+UNI;
    var ind=$('r-indicador');ind.classList.toggle('fuera',d.supera_limite);
    var txt=d.supera_episodio?T('ind_episodio',{g:fmt(d.episodio_g,0),u:fmt(d.episodio_g/(d.limite_g/d.limite_ube),0)}):d.supera_limite?T('ind_supera',{p:fmt(d.pct_limite,0)}):T('ind_dentro',{p:fmt(d.pct_limite,0)});
    $('r-ind-txt').textContent=txt;
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{u:fmt(d.ube,1),g:fmt(d.gramos,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  $('c-ejemplo_bebida').addEventListener('change',function(){
    var v=this.value;if(!v)return;var p=v.split('|');
    $('c-volumen_ml').value=p[0];$('c-graduacion').value=p[1];$('c-bebidas').value=1;
    ['volumen_ml','graduacion','bebidas'].forEach(sincronizar);pintar();});
  ['volumen_ml','graduacion'].forEach(function(k){$('c-'+k).addEventListener('input',function(){$('c-ejemplo_bebida').value='';});});
  iniciarCopiar(ids,CON_SEXO?['sexo']:[]);pintar();
})();
