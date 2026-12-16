(function(){
  var ids=['peso_kg','minutos'],todos=['actividad','peso_kg','minutos'],voz=null,GRUPOS=[],REF=['17190','12050','01030','18240','02150','15610'];
  ACTIVIDADES.forEach(function(a){if(GRUPOS.indexOf(a[0])<0)GRUPOS.push(a[0]);});
  var sel=$('c-actividad'),html='';
  GRUPOS.forEach(function(g){
    html+='<optgroup label="'+escapar(T('g_'+g))+'">';
    ACTIVIDADES.forEach(function(a){if(a[0]===g)html+='<option value="'+a[1]+'">'+escapar(T('a_'+a[1]))+'</option>';});
    html+='</optgroup>';
  });
  sel.innerHTML=html;
  sel.value=String(CFG.actividad_defecto||'17200');
  var U=CFG.unidades||['kg'],unidad=U[0],CAMPOS={kg:conf('peso_kg'),lb:conf('peso_lb')};
  function rangoPeso(){var c=CAMPOS[unidad];var p=$('c-peso_kg'),q=$('s-peso_kg');p.min=c.min;p.max=c.max;q.min=c.rmin!==undefined?c.rmin:c.min;q.max=c.rmax!==undefined?c.rmax:c.max;q.step=c.paso_rango||1;}
  if(U.length>1)$('b-unidad').classList.remove('cx-oculto');
  CFG.campos.peso_kg=CAMPOS[unidad];
  var r0=document.querySelector('input[name="unidad"][value="'+U[0]+'"]');if(r0)r0.checked=true;
  ids.forEach(iniciarCampo);parametrosUrl(todos,['unidad']);
  var rad=document.querySelector('input[name="unidad"]:checked');unidad=(rad&&U.indexOf(rad.value)>=0)?rad.value:U[0];
  var rsel=document.querySelector('input[name="unidad"][value="'+unidad+'"]');if(rsel)rsel.checked=true;
  $('u-peso').textContent=unidad;rangoPeso();ids.forEach(sincronizar);
  if(!sel.value)sel.value=String(CFG.actividad_defecto||'17200');
  function entrada(){var e=leerCampos('c-',todos);if(unidad==='lb'){e.peso_lb=e.peso_kg;delete e.peso_kg;}return e;}
  function pesoKg(e){return unidad==='lb'?Number(e.peso_lb)*0.45359237:Number(e.peso_kg);}
  function barras(d,e){
    var cod=String(e.actividad),peso=pesoKg(e),h=+e.minutos/60,filas=[[T('a_'+cod),d.kcal,'cx-a']];
    REF.forEach(function(c){if(c!==cod)filas.push([T('a_'+c),metDe(c)*peso*h,'cx-b']);});
    filas.sort(function(a,b){return b[1]-a[1];});
    var W=640,fila=34,ml=210,mr=80,max=filas[0][1]||1,H=filas.length*fila+6,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(x,k){var y=k*fila+4,w=Math.max(2,(W-ml-mr)*x[1]/max),nom=x[0].length>34?x[0].slice(0,33)+'…':x[0];
      s+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(nom)+'</text><rect class="'+x[2]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="4"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+fmt(x[1],0)+'</text>';});
    $('g-act').innerHTML=s+'</svg>';
  }
  function pintar(){
    var e=entrada();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-kcal').innerHTML=fmt(d.kcal,0)+'<small>kcal</small>';
    $('r-nota').textContent=T('nota_cifra',{a:T('a_'+e.actividad)});
    $('r-met').textContent=fmt(d.met,1)+' MET';
    $('r-hora').textContent=fmt(d.kcal_hora,0)+' kcal';
    $('r-codigo').textContent=e.actividad;
    barras(d,e);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{k:fmt(d.kcal,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  sel.addEventListener('change',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===unidad)return;var v=parseFloat($('c-peso_kg').value),f=(unidad==='kg'&&nueva==='lb')?1/0.45359237:(unidad==='lb'&&nueva==='kg')?0.45359237:1;
    unidad=nueva;CFG.campos.peso_kg=CAMPOS[unidad];rangoPeso();$('u-peso').textContent=unidad;
    if(isFinite(v)){$('c-peso_kg').value=Math.round(v*f*10)/10;sincronizar('peso_kg');}
    pintar();});});
  iniciarCopiar(todos,['unidad']);pintar();
})();
