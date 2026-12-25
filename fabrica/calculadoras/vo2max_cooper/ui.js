(function(){
  var voz=null,U=CFG.unidades||['m'],unidad=U[0],CAMPOS={m:conf('distancia'),mi:conf('distancia_mi')},REF=[1600,2000,2400,2800,3200];
  function radio(v){return document.querySelector('input[name="unidad"][value="'+v+'"]');}
  function rango(){var c=CAMPOS[unidad],n=$('c-distancia'),s=$('s-distancia');CFG.campos.distancia=c;n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango;$('u-dist').textContent=unidad;}
  if(U.length>1)$('b-unidad').classList.remove('cx-oculto');
  CFG.campos.distancia=CAMPOS[unidad];radio(unidad).checked=true;
  iniciarCampo('distancia');parametrosUrl(['distancia'],['unidad']);
  var r=document.querySelector('input[name="unidad"]:checked');unidad=(r&&U.indexOf(r.value)>=0)?r.value:U[0];
  radio(unidad).checked=true;rango();sincronizar('distancia');
  function entrada(){var v=$('c-distancia').value;return unidad==='mi'?{distancia_mi:v}:{distancia_m:v};}
  function barras(d){
    var filas=[[T('tu_resultado'),d.distancia_m,d.vo2max,'cx-a']];
    REF.forEach(function(m){filas.push([unidad==='mi'?fmt(m/M_POR_MILLA,2)+' mi':fmt(m,0)+' m',m,(m-504.9)/44.73,'cx-b']);});
    filas.sort(function(a,b){return a[1]-b[1];});
    var W=640,fila=28,ml=150,mr=60,mx=Math.max.apply(null,filas.map(function(x){return x[2];})),H=filas.length*fila+8,s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    filas.forEach(function(x,k){var y=k*fila+4,w=Math.max(2,(W-ml-mr)*x[2]/mx);
      s+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+15)+'" text-anchor="end">'+escapar(x[0])+'</text><rect class="'+x[3]+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="20" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+15)+'">'+fmt(x[2],1)+'</text>';});
    $('g-vo2').innerHTML=s+'</svg>';
  }
  function pintar(){
    var d=detalle(entrada());
    if(d.error){mostrarError(d.error+'_'+unidad);return;}
    mostrarError('');
    $('r-vo2').innerHTML=fmt(d.vo2max,1)+'<small>ml/kg/min</small>';
    $('r-met').textContent=fmt(d.met,1)+' MET';
    $('r-vel').textContent=unidad==='mi'?fmt(d.velocidad_kmh/1.609344,1)+' mph':fmt(d.velocidad_kmh,1)+' km/h';
    barras(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:fmt(d.vo2max,1)});},700);
  }
  ligarCampo('distancia',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(b){b.addEventListener('change',function(){
    var v=parseFloat($('c-distancia').value),nueva=b.value;if(nueva===unidad)return;unidad=nueva;rango();
    if(isFinite(v)){$('c-distancia').value=unidad==='mi'?Math.round(v/M_POR_MILLA*100)/100:Math.round(v*M_POR_MILLA);sincronizar('distancia');}
    pintar();});});
  iniciarCopiar(['distancia'],['unidad']);pintar();
})();
