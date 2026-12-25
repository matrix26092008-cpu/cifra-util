(function(){
  var ids=['modo','unidad','angulo','valor'],nums=['angulo','valor'],voz=null;
  parametrosUrl(['modo','unidad'],[]);
  if(['razones','arcsen','arccos','arctan'].indexOf($('c-modo').value)<0)$('c-modo').value='razones';
  if($('c-unidad').value!=='rad')$('c-unidad').value='grados';
  parametrosUrl(nums,[]);nums.forEach(iniciarCampo);nums.forEach(sincronizar);
  function n(x){return _formato({maximumFractionDigits:6}).format(Math.abs(x)<5e-7?0:x);}
  function fila(t,v){return '<li><span>'+escapar(t)+'</span><b>'+v+'</b></li>';}
  function ang(g,u){return u==='rad'?n(g*Math.PI/180)+' rad':n(g)+'°';}
  function circulo(angulos){
    var W=300,C=150,R=110,h='<svg viewBox="0 0 '+W+' '+W+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    h+='<line class="cx-eje" x1="15" x2="285" y1="'+C+'" y2="'+C+'"/><line class="cx-eje" x1="'+C+'" x2="'+C+'" y1="15" y2="285"/>';
    h+='<circle class="cx-eje" cx="'+C+'" cy="'+C+'" r="'+R+'" fill="none"/>';
    angulos.forEach(function(g,i){
      var t=g*Math.PI/180,x=C+R*Math.cos(t),y=C-R*Math.sin(t);
      h+='<line class="'+(i?'cx-lb':'cx-la')+'" x1="'+C+'" y1="'+C+'" x2="'+x.toFixed(1)+'" y2="'+y.toFixed(1)+'"/>';
      if(!i)h+='<line class="cx-lb" x1="'+x.toFixed(1)+'" y1="'+y.toFixed(1)+'" x2="'+x.toFixed(1)+'" y2="'+C+'"/>';
      h+='<circle class="'+(i?'cx-b':'cx-a')+'" cx="'+x.toFixed(1)+'" cy="'+y.toFixed(1)+'" r="5"/>';
    });
    $('g-circulo').innerHTML=h+'</svg>';
  }
  function rangoValor(m){
    var s=$('s-valor'),t=m==='arctan'?10:1;
    s.min=-t;s.max=t;s.step=m==='arctan'?0.1:0.01;s.value=$('c-valor').value;pintarRango(s);
  }
  function pintar(){
    var e=leerCampos('c-',ids),m=e.modo,u=e.unidad,dir=m==='razones';
    $('f-angulo').classList.toggle('cx-oculto',!dir);
    $('f-valor').classList.toggle('cx-oculto',dir);
    $('u-angulo').textContent=u==='rad'?'rad':'°';
    $('a-modo').textContent=dir?'':T('ayuda_'+m);
    if(!dir)rangoValor(m);
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var tan=d.tan===null?T('no_existe'):n(d.tan),p,h='';
    if(dir){
      p=n(d.sen);
      $('r-etq').textContent=T('res_sen');
      h=fila(T('res_cos'),n(d.cos))+fila(T('res_tan'),escapar(tan))+fila(T('res_grados'),n(d.grados)+'°')+fila(T('res_rad'),n(d.rad)+' rad')+fila(T('res_vuelta'),ang(d.vuelta,u));
      $('r-nota').textContent=d.tan===null?T('nota_tan'):'';
      circulo([d.grados]);
    }else{
      p=n(d.resultado)+(u==='rad'?' rad':'°');
      $('r-etq').textContent=T('res_angulo');
      h=fila(T('res_grados'),n(d.grados)+'°')+fila(T('res_rad'),n(d.rad)+' rad')+fila(T('res_sols'),d.soluciones.map(function(g){return ang(g,u);}).join(' ; '))+fila(T('res_sen'),n(d.sen))+fila(T('res_cos'),n(d.cos))+fila(T('res_tan'),escapar(tan));
      $('r-nota').textContent=T('nota_'+m);
      circulo([d.grados].concat(d.soluciones.filter(function(g){return Math.abs(g-d.vuelta)>1e-7;})));
    }
    $('r-principal').textContent=p;
    $('r-lista').innerHTML=h;
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{e:$('r-etq').textContent,r:p});},700);
  }
  $('c-modo').addEventListener('change',pintar);
  $('c-unidad').addEventListener('change',function(){
    var u=$('c-unidad').value,c=$('c-angulo'),s=$('s-angulo'),v=Number(c.value),t=u==='rad'?6.2832:360;
    if(c.value!==''&&isFinite(v))c.value=+(u==='rad'?v*Math.PI/180:v*180/Math.PI).toPrecision(15);
    s.min=-t;s.max=t;s.step=u==='rad'?0.01:1;sincronizar('angulo');pintar();
  });
  if($('c-unidad').value==='rad'){
    var s=$('s-angulo');s.min=-6.2832;s.max=6.2832;s.step=0.01;
    if(!/[?&]angulo=/.test(location.search))$('c-angulo').value=0.523599;
    sincronizar('angulo');
  }
  nums.forEach(function(k){ligarCampo(k,pintar);});
  iniciarCopiar(ids,[]);pintar();
})();
