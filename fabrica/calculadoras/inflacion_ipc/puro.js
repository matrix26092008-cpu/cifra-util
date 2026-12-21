/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/inflacion_ipc.py. Usa la variable global DATOS:
   {primero:"AAAA-MM", ultimo:"AAAA-MM", v:[índices mensuales consecutivos desde «primero»; null si el organismo no publicó ese mes]} (INE para España; BLS, ONS, Destatis, INSEE e ISTAT en las variantes por país). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function ordinal(p){
  if(typeof p!=='string'||!/^\d{4}-(0[1-9]|1[0-2])$/.test(p))return null;
  return parseInt(p.slice(0,4),10)*12+parseInt(p.slice(5),10)-1;
}
function textoMes(o){var a=Math.floor(o/12),m=o%12+1;return a+'-'+(m<10?'0':'')+m;}
function indiceDe(p){
  var o=ordinal(p),o0=ordinal(DATOS.primero);
  if(o===null)return null;
  var k=o-o0;
  if(k<0||k>=DATOS.v.length)return null;
  return DATOS.v[k];
}
function detalle(e){
  var c=num(e.cantidad);
  if(!(c>0&&c<=1e12))return {error:'cantidad'};
  var iD=indiceDe(e.desde),iH=indiceDe(e.hasta);
  if(iD===null)return {error:'desde'};
  if(iH===null)return {error:'hasta'};
  var o=ordinal(e.desde),oh=ordinal(e.hasta),paso=oh>=o?12:-12,pts=[],p=o;
  while(paso>0?p<=oh:p>=oh){pts.push(p);p+=paso;}
  if(pts[pts.length-1]!==oh)pts.push(oh);
  var tabla=pts.map(function(q){var t=textoMes(q),ix=indiceDe(t);return {periodo:t,indice:ix,valor:c*ix/iD};}).filter(function(r){return r.indice!==null;});
  return {cantidad_actualizada:c*iH/iD,variacion_pct:(iH/iD-1)*100,indice_desde:iD,indice_hasta:iH,diferencia:c*(iH/iD-1),tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cantidad_actualizada;}
