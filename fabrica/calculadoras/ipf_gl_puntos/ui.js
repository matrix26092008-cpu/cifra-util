(function(){
  var ids=['total','peso_corporal'],RAD=['sexo','equipo','prueba'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,RAD);ids.forEach(sincronizar);
  function rad(n){var r=document.querySelector('input[name="'+n+'"]:checked');return r?r.value:'';}
  function entrada(){var e=leerCampos('c-',ids);RAD.forEach(function(n){e[n]=rad(n);});return e;}
  function curva(e,w){
    var k=e.sexo+'|'+e.equipo+'|'+e.prueba,W=640,H=230,ml=46,mr=14,mt=14,mb=34,x0=40,x1=200,pts=[],max=0,i,v;
    for(i=0;i<=80;i++){v=coefSinRedondear(k,x0+i*2);if(v>0){pts.push([x0+i*2,v]);if(v>max)max=v;}}
    var es=escala(max),X=function(a){return ml+(W-ml-mr)*(a-x0)/(x1-x0);},Y=function(c){return H-mb-(H-mt-mb)*c/es.tope;};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">'+ejeY(W,H,ml,mr,mt,mb,es.tope,es.paso,Y);
    [40,80,120,160,200].forEach(function(a){h+='<text class="cx-txt" x="'+X(a).toFixed(1)+'" y="'+(H-12)+'" text-anchor="middle">'+a+'</text>';});
    h+='<path class="cx-la" d="'+pts.map(function(p,j){return (j?'L':'M')+X(p[0]).toFixed(1)+' '+Y(p[1]).toFixed(1);}).join(' ')+'"/>';
    var c=coefSinRedondear(k,w);
    if(c>0)h+='<circle class="cx-c" cx="'+X(w).toFixed(1)+'" cy="'+Y(c).toFixed(1)+'" r="6"/>';
    $('g-coef').innerHTML=h+'<text class="cx-txt" x="'+(W-mr)+'" y="'+(H-1)+'" text-anchor="end">kg</text></svg>';
  }
  function pintar(){
    var e=entrada(),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-puntos').innerHTML=fmt(d.puntos,2)+'<small>'+T('uni_puntos')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-coef').textContent=fmt(d.coeficiente,6);
    $('r-100').textContent=fmt(d.total_para_100,1)+' kg';
    curva(e,+e.peso_corporal);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:fmt(d.puntos,2)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  RAD.forEach(function(n){Array.prototype.forEach.call(document.querySelectorAll('input[name="'+n+'"]'),function(r){r.addEventListener('change',pintar);});});
  iniciarCopiar(ids,RAD);pintar();
})();
