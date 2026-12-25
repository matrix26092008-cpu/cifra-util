(function(){
  var ids=['a1','b1','c1','d1','a2','b2','c2','d2','a3','b3','c3','d3'],voz=null;
  parametrosUrl(ids,[]);ids.forEach(iniciarCampo);
  function n(x){return x!==0&&Math.abs(x)<1e-5?_formato({notation:'scientific',maximumFractionDigits:3}).format(x):_formato({maximumFractionDigits:6}).format(x+0);}
  function fila(t,v){return '<li><span>'+escapar(t)+'</span><b>'+v+'</b></li>';}
  function expr(p){
    var s=p[0]!==0?n(p[0]):'',nom=['t','s','u'];
    p[1].forEach(function(c,i){
      if(c===0)return;
      var a=Math.abs(c),t=(a===1?'':n(a)+'·')+nom[i];
      s+=s?(c<0?' − ':' + ')+t:(c<0?'−':'')+t;
    });
    return s||'0';
  }
  function matriz(R){
    var h='<table class="num" style="margin:0 auto;border-collapse:collapse"><tr><th scope="col">x</th><th scope="col">y</th><th scope="col">z</th><th scope="col">=</th></tr>';
    R.forEach(function(f){h+='<tr>'+f.map(function(v,j){return '<td style="padding:.3rem .7rem;text-align:right'+(j===3?';border-left:2px solid var(--cx-acento)':'')+'">'+n(v)+'</td>';}).join('')+'</tr>';});
    $('g-matriz').innerHTML=h+'</table>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var p=d.tipo==='unica'?'x = '+n(d.x)+' ; y = '+n(d.y)+' ; z = '+n(d.z):T('r_'+d.tipo);
    $('r-principal').textContent=p;
    $('r-nota').textContent=T('nota_'+d.tipo);
    var h='';
    if(d.param){
      ['x','y','z'].forEach(function(v,i){h+=fila(v,escapar(expr(d.param[i])));});
    }
    h+=fila(T('res_rango'),d.rango)+fila(T('res_ampliado'),d.rango_ampliado)+fila(T('res_det'),n(d.det))+fila(T('res_detx'),n(d.det_x))+fila(T('res_dety'),n(d.det_y))+fila(T('res_detz'),n(d.det_z));
    if(d.tipo==='infinitas')h+=fila(T('res_libres'),d.libres);
    $('r-lista').innerHTML=h;
    matriz(d.reducida);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:p});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
