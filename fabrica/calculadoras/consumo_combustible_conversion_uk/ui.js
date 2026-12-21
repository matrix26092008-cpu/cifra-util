(function(){
  var ids=['valor'],voz=null,UN={l100:'l/100 km',kml:'km/l',mpg:'mpg'},EJ={l100:6.5,kml:15,mpg:35},actual='l100';
  function de(){var r=document.querySelector('input[name="de"]:checked');return r?r.value:'l100';}
  function rango(u){var c=conf('valor_'+u),n=$('c-valor'),s=$('s-valor');n.min=c.min;n.max=c.max;s.min=c.rmin;s.max=c.rmax;s.step=c.paso_rango;}
  parametrosUrl(ids,['de']);actual=de();
  if($('c-valor').value==='')$('c-valor').value=EJ[actual];
  $('c-valor').step='any';rango(actual);sincronizar('valor');
  function pintar(){
    var u=de(),e=leerCampos('c-',ids);e.de=u;
    $('u-valor').textContent=UN[u];
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    var L=fmt(d.l100,2)+' l/100 km',K=fmt(d.kml,2)+' km/l',M=fmt(d.mpg,1)+' mpg';
    $('r-l100').textContent=L;$('r-kml').textContent=K;$('r-mpg').textContent=M;
    $('r-principal').innerHTML=fmt(d.l100,2)+'<small>l/100 km</small>';
    $('r-nota').textContent=T('nota',{m:M,k:K});
    /* kilómetros que se recorren con 10 litros y con un galón de EE. UU. */
    var k10=d.kml*10,kg=d.kml*L_GALON_IMP,W=640,ml=190,mr=90,max=Math.max(k10,kg),w1=(W-ml-mr)*k10/max,w2=(W-ml-mr)*kg/max;
    var s='<svg viewBox="0 0 '+W+' 96" role="img" aria-label="'+escapar(T('aria_graf'))+'">'
      +'<text class="cx-txt-f" x="'+(ml-10)+'" y="30" text-anchor="end">'+escapar(T('con_10'))+'</text><rect class="cx-a" x="'+ml+'" y="12" width="'+w1.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w1+8).toFixed(1)+'" y="30">'+fmt(k10,0)+' km</text>'
      +'<text class="cx-txt-f" x="'+(ml-10)+'" y="72" text-anchor="end">'+escapar(T('con_gal'))+'</text><rect class="cx-b" x="'+ml+'" y="54" width="'+w2.toFixed(1)+'" height="26" rx="4"/><text class="cx-txt-f" x="'+(ml+w2+8).toFixed(1)+'" y="72">'+fmt(kg,0)+' km</text></svg>';
    $('g-gasto').innerHTML=s;
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:fmt(Number(e.valor),2)+' '+UN[u],l:L,k:K,m:M});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="de"]'),function(r){r.addEventListener('change',function(){
    var nueva=r.value;if(nueva===actual)return;var v=parseFloat($('c-valor').value),d=detalle({de:actual,valor:v});
    actual=nueva;rango(actual);
    if(!d.error){var x=d[actual];$('c-valor').value=Math.round(x*100)/100;sincronizar('valor');}
    pintar();});});
  iniciarCopiar(ids,['de']);pintar();
})();
