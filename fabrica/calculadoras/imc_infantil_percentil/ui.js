(function(){
  var ids=['meses','peso','talla'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['sexo']);ids.forEach(sincronizar);

  var UNI=CFG.unidades||['metrico'],tieneImp=UNI.indexOf('imperial')>=0,imp=false,LB=2.2046226218,IN=1/2.54,CM={},CI={};
  function Tx(k,d){return (I18N.t&&I18N.t[k]!==undefined)?I18N.t[k]:d;}
  function uniSpan(id){return $(id).parentNode.querySelector('.cx-uni');}
  function fijar(id,c){CFG.campos[id]=c;var n=$('c-'+id),s=$('s-'+id);if(c.min!==undefined)n.min=c.min;if(c.max!==undefined)n.max=c.max;if(s){s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;}}
  function montarUnidades(){
    var cont=$('c-peso').parentNode.parentNode.parentNode,fs=document.createElement('fieldset');
    CM.peso=conf('peso');CM.talla=conf('talla');CI.peso=conf('peso_lb');CI.talla=conf('talla_in');
    fs.className='cx-modo';fs.id='b-unidad';
    fs.innerHTML='<legend>'+escapar(Tx('unidad','Units'))+'</legend><div class="cx-seg"><label><input type="radio" name="unidad" value="imperial"><span>lb · in</span></label><label><input type="radio" name="unidad" value="metrico"><span>kg · cm</span></label></div>';
    cont.insertBefore(fs,cont.firstChild);
  }
  function aplicar(nuevo,convertir){
    var antes=imp,pv=parseFloat($('c-peso').value),tv=parseFloat($('c-talla').value);
    imp=(nuevo==='imperial');
    var r=document.querySelector('input[name="unidad"][value="'+nuevo+'"]');if(r)r.checked=true;
    fijar('peso',imp?CI.peso:CM.peso);fijar('talla',imp?CI.talla:CM.talla);
    uniSpan('c-peso').textContent=imp?'lb':'kg';uniSpan('c-talla').textContent=imp?'in':'cm';
    if(convertir&&antes!==imp){
      if(isFinite(pv))$('c-peso').value=Math.round(pv*(imp?LB:1/LB)*10)/10;
      if(isFinite(tv))$('c-talla').value=Math.round(tv*(imp?IN:2.54)*10)/10;
    }
    sincronizar('peso');sincronizar('talla');
  }
  function entrada(){
    var e=leerCampos('c-',ids),r=document.querySelector('input[name="sexo"]:checked');
    e.sexo=r?r.value:'';
    if(imp)e.unidades='imperial';
    return e;
  }
  function iniciarUnidades(){
    if(!tieneImp)return;
    montarUnidades();
    var url=/[?&]peso=/.test(location.search);
    parametrosUrl([],['unidad']);
    var rad=document.querySelector('input[name="unidad"]:checked'),sis=rad?rad.value:UNI[0];
    if(sis==='imperial'&&!url){$('c-peso').value=CI.peso.valor;$('c-talla').value=CI.talla.valor;}
    aplicar(sis,false);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){aplicar(r.value,true);pintar();});});
  }
  function fp(p){return p<0.1?'< '+fmt(0.1,1):(p>99.9?'> '+fmt(99.9,1):fmt(p,1));}
  function sexoAct(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'nino';}
  function grafico(d,m){
    var W=640,H=230,ml=42,mr=14,mt=14,mb=36,tab=DATOS.imc[sexoAct()],i,k,lo=1e9,hi=-1e9,x,pts=[[],[],[]],ks=[-2,0,2];
    for(i=0;i<tab.length;i++){for(k=0;k<3;k++){var v=corte(tab[i][0],tab[i][1],tab[i][2],ks[k]);pts[k].push(v);if(v<lo)lo=v;if(v>hi)hi=v;}}
    lo=Math.min(lo,d.imc);hi=Math.max(hi,d.imc);lo=Math.floor(lo/2)*2;hi=Math.ceil(hi/2)*2;
    var X=function(mes){return ml+(W-ml-mr)*mes/228;},Y=function(v){return mt+(H-mt-mb)*(hi-v)/(hi-lo);};
    var h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    for(var g=lo;g<=hi;g+=(hi-lo>16?4:2)){h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+Y(g).toFixed(1)+'" y2="'+Y(g).toFixed(1)+'"/><text class="cx-txt" x="'+(ml-6)+'" y="'+(Y(g)+4).toFixed(1)+'" text-anchor="end">'+g+'</text>';}
    for(var a=0;a<=18;a+=3){h+='<text class="cx-txt" x="'+X(a*12).toFixed(1)+'" y="'+(H-mb+16)+'" text-anchor="middle">'+a+'</text>';}
    h+='<text class="cx-txt" x="'+((ml+W-mr)/2).toFixed(1)+'" y="'+(H-4)+'" text-anchor="middle">'+escapar(T('g_edad'))+'</text>';
    [0,2].forEach(function(k2){h+='<path class="cx-lb" d="'+pts[k2].map(function(v,n){return (n?'L':'M')+X(n).toFixed(1)+' '+Y(v).toFixed(1);}).join(' ')+'"/>';});
    h+='<path class="cx-la" d="'+pts[1].map(function(v,n){return (n?'L':'M')+X(n).toFixed(1)+' '+Y(v).toFixed(1);}).join(' ')+'"/>';
    h+='<line class="cx-eje" x1="'+X(m).toFixed(1)+'" x2="'+X(m).toFixed(1)+'" y1="'+mt+'" y2="'+(H-mb)+'" style="stroke:var(--cx-gris)"/><circle class="cx-c" cx="'+X(m).toFixed(1)+'" cy="'+Y(d.imc).toFixed(1)+'" r="6"/>';
    $('g-perc').innerHTML=h+'</svg><p class="cx-ayuda">'+escapar(T('g_leyenda'))+'</p>';
  }
  function pintar(){
    var d=detalle(entrada());
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var m=parseInt($('c-meses').value,10),a=Math.floor(m/12);
    $('r-edad-txt').textContent=a>0?T('edad_txt',{a:a,m:m-a*12}):T('ayuda_meses');
    $('r-pp').innerHTML=fp(d.percentil)+'<small>%</small>';
    $('r-nota').textContent=Math.abs(d.z)>3?T('nota_fuera'):T('nota_cifra',{m:fmt(m,0)});
    $('r-z').textContent=fmt(d.z,2);
    $('r-imc').textContent=fmt(d.imc,1)+' kg/m²';
    $('r-med').textContent=fmt(d.mediana,1)+' kg/m²';
    $('r-tabla').textContent=m<=60?T('tabla_patron'):T('tabla_ref');
    grafico(d,m);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:fp(d.percentil),z:fmt(d.z,2),i:fmt(d.imc,1)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarUnidades();
  iniciarCopiar(ids,tieneImp?['sexo','unidad']:['sexo']);pintar();
})();
