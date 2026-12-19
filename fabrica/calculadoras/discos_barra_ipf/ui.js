(function(){
  var ids=['peso_total'],RAD=['collares'],voz=null,NOM=[['d25',25],['d20',20],['d15',15],['d10',10],['d5',5],['d2_5',2.5],['d1_25',1.25]];
  ids.forEach(iniciarCampo);parametrosUrl(ids,RAD);ids.forEach(sincronizar);
  function rad(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function barra(d){
    var W=640,H=150,cy=75,x=40,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    h+='<rect class="cx-b" x="10" y="'+(cy-5)+'" width="'+(W-20)+'" height="10" rx="3"/>';
    NOM.forEach(function(n){
      for(var i=0;i<d[n[0]];i++){
        var alto=22+n[1]*(100/25)*0.9,ancho=n[1]>=10?16:9;
        h+='<rect class="'+(n[1]>=15?'cx-a':'cx-c')+'" x="'+x+'" y="'+(cy-alto/2).toFixed(1)+'" width="'+ancho+'" height="'+alto.toFixed(1)+'" rx="2"/>';
        if(n[1]>=10)h+='<text class="cx-txt" x="'+(x+ancho/2)+'" y="'+(cy+alto/2+14).toFixed(1)+'" text-anchor="middle">'+fmt(n[1],n[1]%1?2:0)+'</text>';
        x+=ancho+3;
      }
    });
    $('g-barra').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle({peso_total:$('c-peso_total').value,collares:rad('collares')});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-lado').innerHTML=fmt(d.discos_lado,0)+'<small>'+T('uni_discos')+'</small>';
    $('r-nota').textContent=d.discos_lado===0?T('nota_vacia'):T('nota_cifra');
    $('r-kg-lado').textContent=fmt(d.por_lado,2)+' kg';
    $('r-total-discos').textContent=fmt(d.discos_total,0);
    barra(d);
    $('r-tabla').innerHTML=NOM.filter(function(n){return d[n[0]]>0;}).map(function(n){return '<tr><td>'+fmt(n[1],n[1]%1?2:0)+' kg</td><td class="n">'+d[n[0]]+'</td><td class="n">'+d[n[0]]*2+'</td></tr>';}).join('')||'<tr><td colspan="3">'+escapar(T('nota_vacia'))+'</td></tr>';
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{n:d.discos_lado});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="collares"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,RAD);pintar();
})();
