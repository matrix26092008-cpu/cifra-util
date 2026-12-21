(function(){
  var num=['distancia_mi','ocupantes'],ids=num.concat(['vehiculo']),voz=null;
  num.forEach(iniciarCampo);parametrosUrl(ids,['trayecto']);num.forEach(sincronizar);
  function trayecto(){var r=document.querySelector('input[name="trayecto"]:checked');return r?r.value:'ida';}
  function kg(x){return fmt(x,x<10?2:x<100?1:0);}
  function barras(d,sel){
    var W=640,fila=26,ml=10,mr=84,H=d.tabla.length*fila+8,max=0,h;
    d.tabla.forEach(function(r){max=Math.max(max,r.kg);});
    h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.tabla.forEach(function(r,k){
      var y=k*fila+4,w=Math.max(2,(W-ml-mr-150)*r.kg/max);
      h+='<text class="cx-txt-f" x="'+(ml+146)+'" y="'+(y+14)+'" text-anchor="end">'+escapar(T('c_'+r.vehiculo))+'</text><rect class="'+(r.vehiculo===sel?'cx-a':'cx-b')+'" x="'+(ml+154)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+154+w+8).toFixed(1)+'" y="'+(y+14)+'">'+kg(r.kg)+' kg</text>';
    });
    $('g-barras').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids);e.trayecto=trayecto();
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var n=+e.ocupantes;
    $('r-total').innerHTML=kg(d.kg_total)+'<small>kg CO₂e</small>';
    $('r-nota').textContent=T('nota_cifra',{v:T('c_'+e.vehiculo)});
    $('r-persona').textContent=kg(d.kg_persona)+' kg CO₂e';
    $('r-km').textContent=fmt(d.km_totales,d.km_totales<100?1:0)+' '+T('uni_dist');
    $('r-factor').textContent=fmt(d.factor,5)+' '+T('uni_factor');
    barras(d,e.vehiculo);
    $('r-tabla').innerHTML=d.tabla.map(function(r){return '<tr><td>'+escapar(T('c_'+r.vehiculo))+'</td><td class="n">'+fmt(r.factor,5)+'</td><td class="n">'+kg(r.kg)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{k:kg(d.kg_total),p:kg(d.kg_persona),n:fmt(n,0)});},700);
  }
  num.forEach(function(k){ligarCampo(k,pintar);});escuchar('c-',['vehiculo'],pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="trayecto"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['trayecto']);pintar();
})();
