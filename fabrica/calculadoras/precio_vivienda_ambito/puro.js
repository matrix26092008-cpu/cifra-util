/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/precio_vivienda_ambito.py. Usa la variable global DATOS. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function valorEn(serie,k){if(!serie)return null;var v=serie[k];return (v===undefined||v===null)?null:v;}
function candidatos(e){
  var c=[];
  if(e.municipio)c.push({tipo:'municipio',id:e.municipio,nombre:DATOS.muni[e.municipio]?DATOS.muni[e.municipio].n:e.municipio,serie:'muni'});
  if(e.provincia){var z=DATOS.zonas[e.provincia];c.push({tipo:'provincia',id:e.provincia,nombre:z.n,serie:z.s});}
  if(e.ccaa)c.push({tipo:'ccaa',id:e.ccaa,nombre:DATOS.zonas[e.ccaa].n,serie:e.ccaa});
  c.push({tipo:'nacional',id:'ES',nombre:'España',serie:'ES'});
  return c;
}
function detalle(e){
  var m2=num(e.m2),ant=e.antiguedad||'total';
  if(!(m2>0&&m2<=100000))return {error:'Escribe los metros cuadrados construidos (entre 1 y 100.000).'};
  if(ant!=='total'&&ant!=='hasta5'&&ant!=='mas5')return {error:'Antigüedad no válida.'};
  var k=DATOS.periodos.indexOf(e.periodo||DATOS.ultimo);
  if(k<0)return {error:'Periodo sin datos.'};
  var cs=candidatos(e);
  for(var j=0;j<cs.length;j++){
    var c=cs[j],v;
    if(c.tipo==='municipio')v=(ant==='total')?valorEn(DATOS.muni[c.id]&&DATOS.muni[c.id].v,k):null;
    else v=valorEn(DATOS.vt[ant][c.serie],k);
    if(v!==null)return {precio:m2*v,valor_m2:v,ambito_tipo:c.tipo,ambito_id:(c.tipo==='municipio')?c.id:c.serie,ambito_nombre:c.nombre,periodo:DATOS.periodos[k],antiguedad_usada:ant,ambito_pedido:cs[0].tipo};
  }
  return {error:'No hay dato para el ámbito elegido.'};
}
function calcular(e){var d=detalle(e);return d.error?null:d.precio;}
