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
  function grafico(d){
    var W=640,H=150,ml=64,mr=14,Z=3.4,X=function(z){return ml+(W-ml-mr)*(Math.max(-Z,Math.min(Z,z))+Z)/(2*Z);};
    var marcas=[[-1.8808,3],[-1.0364,15],[0,50],[1.0364,85],[1.8808,97]],h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [[T('g_peso'),d.z_peso,34],[T('g_talla'),d.z_talla,92]].forEach(function(f){
      var y=f[2];
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+4)+'" text-anchor="end">'+escapar(f[0])+'</text>'
        +'<rect class="cx-b" x="'+X(-Z).toFixed(1)+'" y="'+(y-7)+'" width="'+(X(Z)-X(-Z)).toFixed(1)+'" height="14" rx="3"/>'
        +'<rect class="cx-a" x="'+X(-1.0364).toFixed(1)+'" y="'+(y-7)+'" width="'+(X(1.0364)-X(-1.0364)).toFixed(1)+'" height="14" opacity=".35"/>';
      marcas.forEach(function(m){h+='<line class="cx-eje" x1="'+X(m[0]).toFixed(1)+'" x2="'+X(m[0]).toFixed(1)+'" y1="'+(y-7)+'" y2="'+(y+7)+'"/>';});
      var x=X(f[1]);
      h+='<path class="cx-c" d="M'+(x-6).toFixed(1)+' '+(y-22)+' L'+(x+6).toFixed(1)+' '+(y-22)+' L'+x.toFixed(1)+' '+(y-9)+' Z"/>';
    });
    marcas.forEach(function(m){h+='<text class="cx-txt" x="'+X(m[0]).toFixed(1)+'" y="'+(H-6)+'" text-anchor="middle">P'+m[1]+'</text>';});
    $('g-perc').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(entrada());
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var m=parseInt($('c-meses').value,10),a=Math.floor(m/12);
    $('r-edad-txt').textContent=a>0?T('edad_txt',{a:a,m:m-a*12}):T('ayuda_meses');
    $('r-pp').innerHTML=fp(d.percentil_peso)+'<small>%</small>';
    $('r-nota').textContent=Math.abs(d.z_peso)>3?T('nota_fuera'):T('nota_cifra',{m:fmt(m,0)});
    $('r-zp').textContent=fmt(d.z_peso,2);
    $('r-pt').textContent=fp(d.percentil_talla)+' %';
    $('r-zt').textContent=fmt(d.z_talla,2);
    $('r-med').textContent=imp?fmt(d.mediana_peso*LB,1)+' lb · '+fmt(d.mediana_talla*IN,1)+' in':fmt(d.mediana_peso,2)+' kg · '+fmt(d.mediana_talla,1)+' cm';
    grafico(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:fp(d.percentil_peso),t:fp(d.percentil_talla)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarUnidades();
  iniciarCopiar(ids,tieneImp?['sexo','unidad']:['sexo']);pintar();
})();
