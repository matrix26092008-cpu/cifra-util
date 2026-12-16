(function(){
  var ids=['edad'],voz=null,GR=[[1,1,'1'],[2,3,'2–3'],[4,8,'4–8'],[9,13,'9–13'],[14,200,'14+']];
  iniciarCampo('edad');parametrosUrl(ids,['sexo','situacion']);sincronizar('edad');
  
  function sexo(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'';}
  function situ(){var r=document.querySelector('input[name="situacion"]:checked');return r?r.value:'ninguna';}
  function entrada(){return {edad:$('c-edad').value,sexo:sexo(),situacion:situ()};}
  function ajustarSituacion(){
    var e=entrada(),ok=(e.sexo==='mujer'&&Number(e.edad)>=14);
    $('b-situacion').classList.toggle('cx-oculto',!ok);if(!ok){var n=document.querySelector('input[name="situacion"][value="ninguna"]');if(n)n.checked=true;}
  }
  function litros(ml){return fmt(ml/1000,ml%100?2:1);}
  function etq(d){return d.ml_min===d.ml_max?litros(d.ml_min)+' L':litros(d.ml_min)+' – '+litros(d.ml_max)+' L';}
  function barras(e,d){
    var W=640,fila=26,H=GR.length*fila+8,ml=64,mr=96,mx=3500,h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    GR.forEach(function(g,k){
      var edad=g[0],r=detalle({edad:edad,sexo:e.sexo,situacion:'ninguna'}),y=k*fila+4,w=(W-ml-mr)*r.ml_min/mx,w2=(W-ml-mr)*r.ml_max/mx,act=(Number(e.edad)>=g[0]&&Number(e.edad)<=g[1]);
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+14)+'" text-anchor="end">'+g[2]+'</text><rect class="'+(act?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+Math.max(w2,w).toFixed(1)+'" height="18" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+Math.max(w,w2)+8).toFixed(1)+'" y="'+(y+14)+'">'+etq(r)+'</text>';
    });
    $('g-agua').innerHTML=h+'</svg>';
  }
  function pintar(){
    ajustarSituacion();
    var e=entrada(),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-agua').innerHTML=(d.ml_min===d.ml_max?litros(d.ml_min):litros(d.ml_min)+' – '+litros(d.ml_max))+'<small>L/'+T('dia')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-vasos').textContent=(d.ml_min===d.ml_max?fmt(d.ml_min/250,1):fmt(d.ml_min/250,1)+' – '+fmt(d.ml_max/250,1))+' '+T('vasos');
    barras(e,d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:etq(d)});},700);
  }
  ligarCampo('edad',pintar);Array.prototype.forEach.call(document.querySelectorAll('input[name="situacion"]'),function(r){r.addEventListener('change',pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarCopiar(ids,['sexo','situacion']);pintar();
})();
