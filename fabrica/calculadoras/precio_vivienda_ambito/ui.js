(function(){
  var TIPOS={municipio:T('tipo_municipio'),provincia:T('tipo_provincia'),ccaa:T('tipo_ccaa'),nacional:T('tipo_nacional')},voz=null;
  function opciones(sel,lista,primera){sel.innerHTML='<option value="">'+escapar(primera)+'</option>'+lista.map(function(o){return '<option value="'+escapar(o[0])+'">'+escapar(o[1])+'</option>';}).join('');}
  function porNombre(a,b){return a[1].localeCompare(b[1],'es');}
  function trimestre(p){return T('trimestre',{t:p.slice(-1),a:p.slice(0,4)});}
  var ccaa=$('c-ccaa'),prov=$('c-provincia'),muni=$('c-municipio'),p=new URLSearchParams(location.search);
  iniciarCampo('m2');parametrosUrl(['m2'],['antiguedad']);sincronizar('m2');
  var listaCcaa=Object.keys(DATOS.zonas).filter(function(k){return DATOS.zonas[k].t==='ccaa';}).map(function(k){return [k,DATOS.zonas[k].n];}).sort(porNombre);
  opciones(ccaa,listaCcaa,T('toda_espana'));
  function cargarProvincias(){
    var ca=ccaa.value,l=ca?DATOS.zonas[ca].prov.map(function(k){return [k,DATOS.zonas[k].n];}).sort(porNombre):[];
    opciones(prov,l,ca?T('toda_comunidad'):T('elige_comunidad'));prov.disabled=!ca;cargarMunicipios();
  }
  function cargarMunicipios(){
    var pv=prov.value,l=pv?Object.keys(DATOS.muni).filter(function(k){return DATOS.muni[k].p===pv;}).map(function(k){return [k,DATOS.muni[k].n];}).sort(porNombre):[];
    opciones(muni,l,!pv?T('elige_provincia'):(l.length?T('sin_municipio'):T('sin_dato_municipal')));muni.disabled=!l.length;
  }
  function ant(){var r=document.querySelector('input[name="antiguedad"]:checked');return r?r.value:'total';}
  function valores(e){
    var k=DATOS.periodos.indexOf(DATOS.ultimo),a=e.antiguedad,out=[];
    candidatos(e).forEach(function(c){var v=(c.tipo==='municipio')?(a==='total'?valorEn(DATOS.muni[c.id]&&DATOS.muni[c.id].v,k):null):valorEn(DATOS.vt[a][c.serie],k);if(v!==null)out.push({tipo:c.tipo,nombre:c.nombre,v:v});});
    return out;
  }
  function barras(vs,usado){
    var W=640,fila=34,H=vs.length*fila+6,ml=170,mr=90,max=Math.max.apply(null,vs.map(function(r){return r.v;})),h='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+escapar(T('graf_titulo'))+'">';
    vs.forEach(function(r,k){var y=k*fila+4,w=(W-ml-mr)*r.v/max,nom=TIPOS[r.tipo]+(r.tipo==='nacional'?'':': '+r.nombre);if(nom.length>26)nom=nom.slice(0,25)+'…';
      h+='<text class="cx-txt-f" x="'+(ml-8)+'" y="'+(y+17)+'" text-anchor="end">'+escapar(nom)+'</text><rect class="'+(r.tipo===usado?'cx-a':'cx-b')+'" x="'+ml+'" y="'+y+'" width="'+w.toFixed(1)+'" height="24" rx="3"/><text class="cx-txt-f" x="'+(ml+w+8).toFixed(1)+'" y="'+(y+17)+'">'+fmt(r.v,0)+'</text>';});
    $('g-ambitos').innerHTML=h+'</svg>';
  }
  function pintar(){
    var e={m2:$('c-m2').value,ccaa:ccaa.value,provincia:prov.value,municipio:muni.value,antiguedad:ant()};
    var d=detalle(e);
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-precio').textContent=dinero(d.precio,0);
    $('r-nota').textContent=T('nota_cifra',{m:fmt(+e.m2,+e.m2%1?1:0)});
    $('r-valor').textContent=fmt(d.valor_m2,1)+' €/m²';
    $('r-ambito').textContent=TIPOS[d.ambito_tipo]+(d.ambito_tipo==='nacional'?'':': '+d.ambito_nombre);
    $('r-periodo').textContent=trimestre(d.periodo);
    $('r-aviso').textContent=d.ambito_tipo!==d.ambito_pedido?T('aviso_ambito',{t:TIPOS[d.ambito_pedido].toLowerCase()}):'';
    barras(valores(e),d.ambito_tipo);
    clearTimeout(voz);voz=setTimeout(function(){$('r-voz').textContent=T('voz',{p:dinero(d.precio,0)});},700);
  }
  ccaa.addEventListener('change',function(){cargarProvincias();pintar();});
  prov.addEventListener('change',function(){cargarMunicipios();pintar();});
  muni.addEventListener('change',pintar);
  ligarCampo('m2',pintar);
  Array.prototype.forEach.call(document.querySelectorAll('input[name="antiguedad"]'),function(r){r.addEventListener('change',pintar);});
  function sel(el,v){if(v&&el.querySelector('option[value="'+v+'"]'))el.value=v;}
  cargarProvincias();
  if(p.has('ccaa')){sel(ccaa,p.get('ccaa'));cargarProvincias();sel(prov,p.get('provincia'));cargarMunicipios();sel(muni,p.get('municipio'));}
  function enlaceViv(){var q=['m2='+encodeURIComponent($('c-m2').value),'antiguedad='+ant()];[['ccaa',ccaa],['provincia',prov],['municipio',muni]].forEach(function(x){if(x[1].value)q.push(x[0]+'='+encodeURIComponent(x[1].value));});return location.origin+location.pathname+'?'+q.join('&');}
  $('c-copiar').addEventListener('click',function(){var u=enlaceViv(),est=$('c-copiado');
    function ok(){est.textContent=T('enlace_copiado');setTimeout(function(){est.textContent='';},3500);}
    function resp(){var t=document.createElement('textarea');t.value=u;t.style.position='fixed';t.style.opacity='0';document.body.appendChild(t);t.select();var r=false;try{r=document.execCommand('copy');}catch(x){}document.body.removeChild(t);if(r)ok();else est.textContent=u;}
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(u).then(ok,resp);else resp();});
  pintar();
})();
