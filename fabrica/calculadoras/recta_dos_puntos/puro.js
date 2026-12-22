/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/recta_dos_puntos.py. */
function numRe(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e6)?v:NaN;
}
function detalle(e){
  var c=['x1','y1','x2','y2'],v={},i;
  for(i=0;i<4;i++){v[c[i]]=numRe(e[c[i]]);if(isNaN(v[c[i]]))return {error:c[i]};}
  if(v.x1===v.x2)return {error:'vertical'};
  var m=(v.y2-v.y1)/(v.x2-v.x1)+0,n=(v.y1*v.x2-v.y2*v.x1)/(v.x2-v.x1)+0;
  if(!isFinite(m)||!isFinite(n)||Math.abs(m)>1e12||Math.abs(n)>1e12)return {error:'vertical'};
  return {resultado:m,pendiente:m,ordenada:n,corte_x:m===0?null:-n/m+0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
