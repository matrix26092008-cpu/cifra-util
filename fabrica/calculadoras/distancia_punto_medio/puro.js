/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distancia_punto_medio.py. */
function numDp(x,vacio){
  if(x===''||x===null||x===undefined)return vacio===undefined?NaN:vacio;
  if(typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e6)?v:NaN;
}
function detalle(e){
  var c=['x1','y1','x2','y2','z1','z2'],v={},i;
  for(i=0;i<6;i++){v[c[i]]=numDp(e[c[i]],i>3?0:undefined);if(isNaN(v[c[i]]))return {error:c[i]};}
  var dx=v.x2-v.x1,dy=v.y2-v.y1,dz=v.z2-v.z1,d=Math.sqrt(dx*dx+dy*dy+dz*dz);
  return {resultado:d,distancia:d,dx:dx,dy:dy,dz:dz,mx:(v.x1+v.x2)/2,my:(v.y1+v.y2)/2,mz:(v.z1+v.z2)/2};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
