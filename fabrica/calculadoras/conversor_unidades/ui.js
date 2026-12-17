(function(){
  var ids=['valor','de','a'],voz=null;
  var EJ=CFG.ejemplos||{longitud:{v:10,de:'km',a:'mi'},masa:{v:70,de:'kg',a:'lb'},volumen:{v:3,de:'gal',a:'L'},temperatura:{v:20,de:'C',a:'F'}};
  function mag(){var r=document.querySelector('input[name="magnitud"]:checked');return r?r.value:'longitud';}
  function llenar(sel,m,sel_v){var h='';Object.keys(UNIDADES[m]).forEach(function(u){h+='<option value="'+u+'">'+escapar(T('u_'+u))+'</option>';});sel.innerHTML=h;sel.value=sel_v;}
  function aplicarMag(m,ej){
    var x=EJ[m];llenar($('c-de'),m,ej&&ej.de?ej.de:x.de);llenar($('c-a'),m,ej&&ej.a?ej.a:x.a);
    if(!ej||ej.v===undefined)$('c-valor').value=x.v;
  }
  parametrosUrl(ids,['magnitud']);
  var m0=mag(),p;try{p=new URLSearchParams(location.search);}catch(e){p=null;}
  var u0=p&&p.get('de')&&UNIDADES[m0][p.get('de')]?p.get('de'):null,u1=p&&p.get('a')&&UNIDADES[m0][p.get('a')]?p.get('a'):null;
  var v0=p&&p.has('valor')?p.get('valor'):null;
  aplicarMag(m0,{de:u0,a:u1,v:v0===null?undefined:v0});
  if(v0!==null)$('c-valor').value=v0;
  function nf(v,m){var a=Math.abs(v),d=m==='temperatura'?2:(a>=1000?2:(a>=1?4:6));return _formato({maximumFractionDigits:d}).format(v);}
  function tex(u,v,m){return nf(v,m)+' '+T('s_'+u);}
  function pintar(){
    var m=mag(),e=leerCampos('c-',ids);e.magnitud=m;
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-principal').innerHTML=nf(d.resultado,m)+'<small>'+escapar(T('s_'+e.a))+'</small>';
    $('r-nota').textContent=nf(Number(e.valor),m)+' '+T('s_'+e.de)+' = '+nf(d.resultado,m)+' '+T('s_'+e.a);
    $('r-todas').innerHTML=Object.keys(d.todas).map(function(u){return '<li><span>'+escapar(T('u_'+u))+'</span><b>'+escapar(tex(u,d.todas[u],m))+'</b></li>';}).join('');
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{v:nf(Number(e.valor),m)+' '+T('u_'+e.de),r:nf(d.resultado,m)+' '+T('u_'+e.a)});},700);
  }
  ids.forEach(function(k){ligarCampo(k,pintar);});
  Array.prototype.forEach.call(document.querySelectorAll('input[name="magnitud"]'),function(r){r.addEventListener('change',function(){aplicarMag(mag());pintar();});});
  $('c-invertir').addEventListener('click',function(){var a=$('c-de').value;$('c-de').value=$('c-a').value;$('c-a').value=a;pintar();});
  iniciarCopiar(ids,['magnitud']);pintar();
})();
