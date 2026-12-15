(function(){
  var TIPOS={municipio:'Municipio',provincia:'Provincia',ccaa:'Comunidad autónoma',nacional:'España'};
  function opciones(sel,lista,primera){sel.innerHTML='<option value="">'+escapar(primera)+'</option>'+lista.map(function(o){return '<option value="'+escapar(o[0])+'">'+escapar(o[1])+'</option>';}).join('');}
  function porNombre(a,b){return a[1].localeCompare(b[1],'es');}
  function trimestre(p){return p.slice(-1)+'.º trimestre de '+p.slice(0,4);}
  var ccaa=$('c-ccaa'),prov=$('c-provincia'),muni=$('c-municipio');
  var listaCcaa=Object.keys(DATOS.zonas).filter(function(k){return DATOS.zonas[k].t==='ccaa';}).map(function(k){return [k,DATOS.zonas[k].n];}).sort(porNombre);
  opciones(ccaa,listaCcaa,'Toda España');
  function cargarProvincias(){
    var ca=ccaa.value,l=ca?DATOS.zonas[ca].prov.map(function(k){return [k,DATOS.zonas[k].n];}).sort(porNombre):[];
    opciones(prov,l,ca?'Toda la comunidad':'Elige primero la comunidad');prov.disabled=!ca;cargarMunicipios();
  }
  function cargarMunicipios(){
    var p=prov.value,l=p?Object.keys(DATOS.muni).filter(function(k){return DATOS.muni[k].p===p;}).map(function(k){return [k,DATOS.muni[k].n];}).sort(porNombre):[];
    opciones(muni,l,!p?'Elige primero la provincia':(l.length?'Sin municipio (usar la provincia)':'Sin dato municipal en esta provincia'));muni.disabled=!l.length;
  }
  function pintar(){
    var d=detalle({m2:$('c-m2').value,ccaa:ccaa.value,provincia:prov.value,municipio:muni.value,antiguedad:$('c-antiguedad').value});
    if(d.error){mostrarError(d.error);return;}
    mostrarError('');
    $('r-precio').textContent=eur(d.precio,0);
    $('r-valor').textContent=fmt(d.valor_m2,1)+' €/m²';
    $('r-ambito').textContent=TIPOS[d.ambito_tipo]+': '+d.ambito_nombre;
    $('r-periodo').textContent=trimestre(d.periodo);
    var av=$('r-aviso'),msg='';
    if(d.ambito_tipo!==d.ambito_pedido)msg='No hay dato de '+TIPOS[d.ambito_pedido].toLowerCase()+' para esta combinación: se ha usado el ámbito más concreto que sí lo tiene.';
    av.textContent=msg;av.style.display=msg?'':'none';
  }
  ccaa.addEventListener('change',function(){cargarProvincias();pintar();});
  prov.addEventListener('change',function(){cargarMunicipios();pintar();});
  muni.addEventListener('change',pintar);
  $('c-m2').addEventListener('input',pintar);$('c-antiguedad').addEventListener('change',pintar);
  cargarProvincias();pintar();
})();
