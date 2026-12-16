(function(){
  var ids=['distancia_km','horas','minutos','segundos','distancia_objetivo_km'],voz=null,K=1.609344,
    UNI=CFG.unidades||['km'],tieneMi=UNI.indexOf('mi')>=0,mi=false,CK={};
  function Tx(k,d){return (I18N.t&&I18N.t[k]!==undefined)?I18N.t[k]:d;}
  function uniSpan(id){return $(id).parentNode.querySelector('.cx-uni');}
  ids.forEach(iniciarCampo);parametrosUrl(ids);ids.forEach(sincronizar);
  function hms(s){s=Math.round(s);var h=Math.floor(s/3600),m=Math.floor((s%3600)/60),x=s%60;
    return (h>0?h+':'+(m<10?'0':'')+m:m)+':'+(x<10?'0':'')+x;}
  function ritmo(s){var t=Math.round(s),m=Math.floor(t/60),x=t%60;return m+':'+(x<10?'0':'')+x;}
  function nombre(n){
    if(n==='media')return T('media');if(n==='maratón')return T('maraton');
    if(mi&&n==='5 km')return Tx('d5k','5K');if(mi&&n==='10 km')return Tx('d10k','10K');return n;
  }
  function marcarPreset(){
    var v=parseFloat($('c-distancia_objetivo_km').value);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="preset"]'),function(r){r.checked=(Math.abs(parseFloat(r.value)-v)<1e-9);});
  }
  function entrada(){
    var e=leerCampos('c-',ids);
    if(mi){e.distancia_mi=e.distancia_km;e.distancia_objetivo_mi=e.distancia_objetivo_km;delete e.distancia_km;delete e.distancia_objetivo_km;}
    return e;
  }
  function fijar(id,c){CFG.campos[id]=c;var n=$('c-'+id),s=$('s-'+id);if(c.min!==undefined)n.min=c.min;if(c.max!==undefined)n.max=c.max;if(s){s.min=c.rmin!==undefined?c.rmin:c.min;s.max=c.rmax!==undefined?c.rmax:c.max;s.step=c.paso_rango||1;}}
  function aplicarUnidad(nueva,convertir){
    var antes=mi,v1=parseFloat($('c-distancia_km').value),v2=parseFloat($('c-distancia_objetivo_km').value);
    mi=(nueva==='mi');
    var r=document.querySelector('input[name="unidad"][value="'+nueva+'"]');if(r)r.checked=true;
    fijar('distancia_km',mi?CK.mi1:CK.km1);fijar('distancia_objetivo_km',mi?CK.mi2:CK.km2);
    uniSpan('c-distancia_km').textContent=mi?'mi':'km';uniSpan('c-distancia_objetivo_km').textContent=mi?'mi':'km';
    var pr=document.querySelectorAll('input[name="preset"]'),kms=[5,10,21.0975,42.195];
    Array.prototype.forEach.call(pr,function(x,i){x.value=String(mi?kms[i]/K:kms[i]);
      var sp=x.parentNode.querySelector('span');if(i<2)sp.textContent=mi?Tx('d5k','5K').replace('5',[5,10][i]):kms[i]+' km';});
    if(convertir&&antes!==mi){
      var f=mi?1/K:K;
      if(isFinite(v1))$('c-distancia_km').value=Math.round(v1*f*100)/100;
      if(isFinite(v2))$('c-distancia_objetivo_km').value=Math.round(v2*f*10000)/10000;
    }
    sincronizar('distancia_km');sincronizar('distancia_objetivo_km');marcarPreset();
  }
  function barras(d){
    var W=640,fila=34,H=d.tabla.length*fila+8,ml=78,mr=88,max=Math.max.apply(null,d.tabla.map(function(r){return r.tiempo_s;})),
      h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('aria_graf'))+'">';
    d.tabla.forEach(function(r,k){
      var y=k*fila+4,w=(W-ml-mr)*r.tiempo_s/max;
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(nombre(r.nombre))+'</text>'
        +'<rect class="cx-b" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/>'
        +'<text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+hms(r.tiempo_s)+'</text>';
    });
    $('g-dist').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e=leerCampos('c-',ids),d=detalle(entrada());
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var uR=mi?'min/mi':'min/km',dObj=+e.distancia_objetivo_km;
    $('r-ritmo').innerHTML=ritmo(mi?d.ritmo_s_mi:d.ritmo_s_km)+'<small>'+uR+'</small>';
    $('r-nota').textContent=T('nota_cifra');
    $('r-vel').textContent=mi?fmt(d.velocidad_mph,2)+' mph':fmt(d.velocidad_kmh,2)+' km/h';
    $('r-tiempo').textContent=hms(d.tiempo_s);
    $('r-etq-pred').textContent=T('res_pred_en',{d:fmt(dObj,Math.min(4,(String(dObj).split('.')[1]||'').length)),u:mi?'mi':'km'});
    $('r-pred').textContent=hms(d.pred_tiempo_s);
    $('r-pred-ritmo').textContent=ritmo(mi?d.pred_ritmo_s_mi:d.pred_ritmo_s_km)+' '+uR+' · '+(mi?fmt(d.pred_velocidad_mph,2)+' mph':fmt(d.pred_velocidad_kmh,2)+' km/h');
    barras(d);
    $('th-ritmo').textContent=mi?Tx('th_ritmo_mi','Pace (min/mi)'):T('th_ritmo');
    $('r-tabla').innerHTML=d.tabla.map(function(r){
      var dist=mi?fmt(r.km/K,2)+' mi':fmt(r.km,r.km%1?4:0)+' km';
      return '<tr><td>'+escapar(nombre(r.nombre))+' ('+dist+')</td><td class="n">'+hms(r.tiempo_s)+'</td><td class="n">'+ritmo(mi?r.ritmo_s_mi:r.ritmo_s_km)+'</td></tr>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{r:ritmo(mi?d.ritmo_s_mi:d.ritmo_s_km),p:hms(d.pred_tiempo_s)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,function(){if(k==='distancia_objetivo_km')marcarPreset();pintar();});});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="preset"]'),function(r){r.addEventListener('change',function(){
    $('c-distancia_objetivo_km').value=r.value;sincronizar('distancia_objetivo_km');pintar();});});
  if(tieneMi){
    var cont=$('c-distancia_km').parentNode.parentNode.parentNode,fs=document.createElement('fieldset');
    CK.km1=conf('distancia_km');CK.km2=conf('distancia_objetivo_km');CK.mi1=conf('distancia_mi');CK.mi2=conf('distancia_objetivo_mi');
    fs.className='cx-modo';fs.id='b-unidad';
    fs.innerHTML='<legend>'+escapar(Tx('unidad','Units'))+'</legend><div class="cx-seg"><label><input type="radio" name="unidad" value="mi"><span>mi</span></label><label><input type="radio" name="unidad" value="km"><span>km</span></label></div>';
    cont.insertBefore(fs,cont.firstChild);
    var url=/[?&]distancia_km=/.test(location.search);
    parametrosUrl([],['unidad']);
    var rad=document.querySelector('input[name="unidad"]:checked'),sis=rad?rad.value:UNI[0];
    if(sis==='mi'&&!url){$('c-distancia_km').value=CK.mi1.valor;$('c-distancia_objetivo_km').value=CK.mi2.valor;}
    aplicarUnidad(sis,false);
    Array.prototype.forEach.call(document.querySelectorAll('input[name="unidad"]'),function(r){r.addEventListener('change',function(){aplicarUnidad(r.value,true);pintar();});});
  }
  marcarPreset();iniciarCopiar(ids,tieneMi?['unidad']:[]);pintar();
})();
