(function(){
  var ids=['velocidad','pendiente','peso','minutos'],radios=['modo','sistema'],voz=null,S=CFG.sistemas||['metrico'];
  function marcado(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:null;}
  function marcar(n,v){var r=document.querySelector('input[name="'+n+'"][value="'+v+'"]');if(r)r.checked=true;}
  var BASE={velocidad:CFG.campos.velocidad,peso:CFG.campos.peso};
  function ajustar(){
    var m=marcado('modo'),imp=marcado('sistema')==='imperial';
    CFG.campos.velocidad=BASE.velocidad[(imp?'imperial_':'metrico_')+m];CFG.campos.peso=BASE.peso[imp?'imperial':'metrico'];
    ['velocidad','peso'].forEach(function(k){var c=CFG.campos[k],n=$('c-'+k),s=$('s-'+k);n.min=c.min;n.max=c.max;s.min=c.min;s.max=c.max;s.step=c.paso_rango;});
    $('u-vel').textContent=imp?'mph':'km/h';$('u-peso').textContent=imp?'lb':'kg';
  }
  if(S.length>1)$('b-sistema').classList.remove('cx-oculto');
  marcar('sistema',S[0]);
  var p;try{p=new URLSearchParams(location.search);}catch(e){p=null;}
  if(p){if(p.has('modo'))marcar('modo',p.get('modo'));if(p.has('sistema')&&S.indexOf(p.get('sistema'))>=0)marcar('sistema',p.get('sistema'));}
  CFG.campos.velocidad=BASE.velocidad[(marcado('sistema')==='imperial'?'imperial_':'metrico_')+marcado('modo')];
  CFG.campos.peso=BASE.peso[marcado('sistema')];
  ids.forEach(iniciarCampo);parametrosUrl(ids,[]);ajustar();ids.forEach(sincronizar);
  function entrada(){var e=leerCampos('c-',ids);e.modo=marcado('modo');e.sistema=marcado('sistema');return e;}
  function barras(d,e){
    var P=[0,3,6,9,12,15],v=Number(e.pendiente);if(P.indexOf(v)<0){P.push(v);P.sort(function(a,b){return a-b;});}
    var filas=P.map(function(g){var x={};for(var k in e)x[k]=e[k];x.pendiente=g;return [g,detalle(x).kcal];});
    var W=640,fila=28,ml=60,mr=70,mx=filas[filas.length-1][1],H=filas.length*fila+8,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(x,k){var y=k*fila+4,w=(W-ml-mr)*x[1]/mx;
      s+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+fmt(x[0],x[0]%1?1:0)+' %</text><rect class="'+(x[0]===v?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+15)+'">'+fmt(x[1],0)+'</text>';});
    $('g-gasto').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=entrada(),d=detalle(e);
    if(d.error){mostrarError(d.error==='velocidad'?'velocidad_'+e.modo+'_'+e.sistema:(d.error==='peso'?'peso_'+e.sistema:d.error));return;}
    mostrarError('');
    $('r-kcal').innerHTML=fmt(d.kcal,0)+'<small>kcal</small>';
    $('r-vo2').textContent=fmt(d.vo2,1)+' ml/kg/min';
    $('r-met').textContent=fmt(d.met,1)+' MET';
    $('r-hora').textContent=fmt(d.kcal_hora,0)+' kcal';
    barras(d,e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{k:fmt(d.kcal,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  var sis=marcado('sistema');
  function defecto(){$('c-velocidad').value=CFG.campos.velocidad.valor;sincronizar('velocidad');}
  Array.prototype.forEach.call(document.querySelectorAll('input[name="modo"]'),function(r){r.addEventListener('change',function(){ajustar();defecto();pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sistema"]'),function(r){r.addEventListener('change',function(){
    if(r.value===sis)return;sis=r.value;var v=parseFloat($('c-velocidad').value),w=parseFloat($('c-peso').value),imp=sis==='imperial';ajustar();
    if(isFinite(v))$('c-velocidad').value=Math.round((imp?v/KM_POR_MILLA:v*KM_POR_MILLA)*10)/10;
    if(isFinite(w))$('c-peso').value=Math.round(imp?w/KG_POR_LIBRA:w*KG_POR_LIBRA);
    sincronizar('velocidad');sincronizar('peso');pintar();});});
  iniciarCopiar(ids,radios);pintar();
})();
