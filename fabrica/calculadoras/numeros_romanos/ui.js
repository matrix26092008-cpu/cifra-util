(function(){
  var ids=['valor'],voz=null;
  parametrosUrl(ids,[]);
  if($('c-valor').value==='')$('c-valor').value=conf('valor').valor;
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var aR=d.sentido==='a_romano';
    $('r-etq').textContent=T(aR?'res_romano':'res_arabigo');
    $('r-principal').textContent=aR?d.romano:fmt(d.numero,0).replace(/ /g,' ');
    $('r-nota').textContent=T('nota',{n:String(d.numero),r:d.romano});
    $('r-arabigo').textContent=String(d.numero);
    $('r-romano').textContent=d.romano;
    $('r-partes').innerHTML=d.partes.map(function(p){return '<li><span>'+escapar(p.simbolo)+'</span><b>'+p.valor+'</b></li>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{n:String(d.numero),r:d.romano});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('.cx-chip[data-v]'),function(b){b.addEventListener('click',function(){$('c-valor').value=b.getAttribute('data-v');pintar();});});
  iniciarCopiar(ids,[]);pintar();
})();
