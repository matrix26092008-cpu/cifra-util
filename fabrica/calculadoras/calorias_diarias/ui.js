(function(){
  var ids=['peso','altura','edad'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['sexo']);ids.forEach(sincronizar);
  function sexo(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'';}
  function rangos(d){
    var W=640,fila=34,ml=8,mr=8,mn=Math.floor(d.sed_min/500)*500,mxv=Math.ceil(d.vig_max/500)*500,H=3*fila+34,
      X=function(v){return ml+(W-ml-mr)*(v-mn)/(mxv-mn);},h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [['sed','cx-b'],['act','cx-a'],['vig','cx-c']].forEach(function(f,i){
      var y=i*fila+6,x0=X(d[f[0]+'_min']),x1=X(d[f[0]+'_max']);
      h+='<text class="cx-txt-f" x="'+ml+'" y="'+(y+12)+'">'+escapar(T('res_'+f[0]))+'</text><rect class="'+f[1]+'" x="'+x0.toFixed(1)+'" y="'+(y+16)+'" width="'+(x1-x0).toFixed(1)+'" height="12" rx="3"/>';
    });
    var yb=3*fila+16,xb=X(d.tmb);
    h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+yb+'" y2="'+yb+'"/>';
    for(var v=mn;v<=mxv;v+=500)h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(yb+14)+'" text-anchor="middle">'+corto(v)+'</text>';
    $('g-cal').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle({sexo:sexo(),peso:$('c-peso').value,altura:$('c-altura').value,edad:$('c-edad').value});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tmb').innerHTML=fmt(d.tmb,0)+'<small>kcal/día</small>';
    $('r-nota').textContent=T('nota_cifra');
    ['sed','act','vig'].forEach(function(k){$('r-'+k).textContent=fmt(d[k+'_min'],0)+' – '+fmt(d[k+'_max'],0)+' kcal';});
    rangos(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.tmb,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['sexo']);pintar();
})();
