(function(){
  var ids=['peso','altura','edad'],voz=null;
  ids.forEach(iniciarCampo);parametrosUrl(ids,['sexo']);ids.forEach(sincronizar);

  var UNI=CFG.unidades||['metrico'],tieneImp=UNI.indexOf('imperial')>=0,imp=false,LB=2.2046226218,campoAlt=$('c-altura').parentNode.parentNode,CM={},CI={};
  function Tx(k,d){return (I18N.t&&I18N.t[k]!==undefined)?I18N.t[k]:d;}
  function uniSpan(id){return $(id).parentNode.querySelector('.cx-uni');}
  function fijar(id,c){CFG.campos[id]=c;var n=$('c-'+id),s=$('s-'+id);if(c.min!==undefined)n.min=c.min;if(c.max!==undefined)n.max=c.max;if(s){s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;}}
  function totalIn(){var f=$('c-ft').value,i=$('c-in').value;if(f===''&&i==='')return '';return (parseFloat(f)||0)*12+(parseFloat(i)||0);}
  function ponerIn(t){t=Math.round(t*10)/10;$('c-ft').value=Math.floor(t/12+1e-9);$('c-in').value=Math.round((t-Math.floor(t/12+1e-9)*12)*10)/10;}
  function sliderAlt(){var s=$('s-alt'),t=totalIn();s.value=t===''?s.min:t;pintarRango(s);}
  function montarImperial(){
    var cont=campoAlt.parentNode,fs=document.createElement('fieldset'),al=document.createElement('div'),e=escapar(T('altura'));
    CM.peso=conf('peso');CM.altura=conf('altura');CI.peso=conf('peso_lb');CI.alt=conf('altura_in');
    fs.className='cx-modo';fs.id='b-unidad';
    fs.innerHTML='<legend>'+escapar(Tx('unidad','Units'))+'</legend><div class="cx-seg"><label><input type="radio" name="unidad" value="imperial"><span>lb · ft</span></label><label><input type="radio" name="unidad" value="metrico"><span>kg · cm</span></label></div>';
    cont.insertBefore(fs,cont.firstChild);
    al.className='cx-campo cx-oculto';al.id='b-alt-imp';
    al.innerHTML='<label for="c-ft">'+e+'</label><div class="cx-fila2"><div class="cx-campo"><div class="cx-entrada"><input id="c-ft" type="number" inputmode="numeric" min="0" max="9" step="any" aria-label="'+e+' (ft)"><span class="cx-uni">ft</span></div></div><div class="cx-campo"><div class="cx-entrada"><input id="c-in" type="number" inputmode="decimal" min="0" max="11.9" step="any" aria-label="'+e+' (in)"><span class="cx-uni">in</span></div></div></div><input class="cx-rango" id="s-alt" type="range" aria-label="'+e+'">';
    cont.insertBefore(al,campoAlt.nextSibling);
    var s=$('s-alt');s.min=CI.alt.rmin;s.max=CI.alt.rmax;s.step=1;
    s.addEventListener('input',function(){ponerIn(+s.value);pintarRango(s);pintar();});
    ['c-ft','c-in'].forEach(function(i){$(i).addEventListener('input',function(){sliderAlt();pintar();});$(i).addEventListener('change',pintar);});
  }
  function aplicar(nuevo,convertir){
    var antes=imp,pv=parseFloat($('c-peso').value),tin=antes?totalIn():'',av=antes?(tin===''?NaN:tin*2.54):parseFloat($('c-altura').value);
    imp=(nuevo==='imperial');
    var r=document.querySelector('input[name="unidad"][value="'+nuevo+'"]');if(r)r.checked=true;
    fijar('peso',imp?CI.peso:CM.peso);uniSpan('c-peso').textContent=imp?'lb':'kg';
    campoAlt.classList.toggle('cx-oculto',imp);$('b-alt-imp').classList.toggle('cx-oculto',!imp);
    if(convertir&&antes!==imp){
      if(isFinite(pv))$('c-peso').value=Math.round(pv*(imp?LB:1/LB)*10)/10;
      if(isFinite(av)){if(imp)ponerIn(av/2.54);else $('c-altura').value=Math.round(av);}
    }
    sincronizar('peso');sincronizar('altura');if(imp)sliderAlt();
  }
  function entradaUnidades(e){
    if(imp){e.altura=totalIn();e.unidades='imperial';}
    return e;
  }
  function iniciarUnidades(){
    if(!tieneImp)return;
    montarImperial();
    var url=/[?&]peso=/.test(location.search);
    parametrosUrl(['ft','in'],['unidad']);
    var rad=document.querySelector('input[name="unidad"]:checked'),sis=rad?rad.value:UNI[0];
    if(sis==='imperial'&&!url){$('c-peso').value=CI.peso.valor;ponerIn(CI.alt.valor);}
    aplicar(sis,false);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){aplicar(r.value,true);pintar();});});
  }

  function sexo(){var r=document.querySelector('input[name="sexo"]:checked');return r?r.value:'';}
  function rangos(d){
    var W=640,fila=34,ml=8,mr=8,mn=Math.floor(d.sed_min/500)*500,mxv=Math.ceil(d.vig_max/500)*500,H=3*fila+34,
      X=function(v){return ml+(W-ml-mr)*(v-mn)/(mxv-mn);},h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    [['sed','cx-b'],['act','cx-a'],['vig','cx-c']].forEach(function(f,i){
      var y=i*fila+6,x0=X(d[f[0]+'_min']),x1=X(d[f[0]+'_max']);
      h+='<text class="cx-txt-f" x="'+ml+'" y="'+(y+12)+'">'+escapar(T('res_'+f[0]))+'</text><rect class="'+f[1]+'" x="'+x0.toFixed(1)+'" y="'+(y+16)+'" width="'+(x1-x0).toFixed(1)+'" height="12" rx="3"/>';
    });
    var yb=3*fila+16,xb=X(d.tmb);
    h+='<line class="cx-eje" x1="'+ml+'" x2="'+(W-mr)+'" y1="'+yb+'" y2="'+yb+'"/>';
    for(var v=mn;v<=mxv;v+=500)h+='<text class="cx-txt" x="'+X(v).toFixed(1)+'" y="'+(yb+14)+'" text-anchor="middle">'+corto(v)+'</text>';
    $('g-cal').innerHTML=h+'</svg>';
  }
  function pintar(){
    var d=detalle(entradaUnidades({sexo:sexo(),peso:$('c-peso').value,altura:$('c-altura').value,edad:$('c-edad').value}));
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-tmb').innerHTML=fmt(d.tmb,0)+'<small>'+Tx('uni_kcal_dia','kcal/día')+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    ['sed','act','vig'].forEach(function(k){$('r-'+k).textContent=fmt(d[k+'_min'],0)+' – '+fmt(d[k+'_max'],0)+' '+Tx('uni_kcal','kcal');});
    rangos(d);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{m:fmt(d.tmb,0)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="sexo"]'),function(r){r.addEventListener('change',pintar);});
  iniciarUnidades();
  iniciarCopiar(tieneImp?ids.concat(['ft','in']):ids,tieneImp?['sexo','unidad']:['sexo']);pintar();
})();
