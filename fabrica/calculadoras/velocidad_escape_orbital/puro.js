/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/velocidad_escape_orbital.py. */
var G_VE=6.67430e-11,C_KMS=299792.458;
function numVe(x,cero){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=0&&(v>0||cero)&&v<=1e15?v:NaN;
}
function detalle(e){
  var m=numVe(e.m);if(isNaN(m))return {error:'m'};
  var r=numVe(e.r);if(isNaN(r))return {error:'r'};
  var h=(e.h===''||e.h===null||e.h===undefined)?0:numVe(e.h,true);if(isNaN(h))return {error:'h'};
  var mu=G_VE*m*1e24,d=(r+h)*1000,escape=Math.sqrt(2*mu/d)/1000,orbital=Math.sqrt(mu/d)/1000;
  if(!(escape>0&&escape<C_KMS))return {error:'rango'};
  return {resultado:escape,escape:escape,orbital:orbital,periodo:2*Math.PI*d/(orbital*1000)/60,gravedad:mu/(d*d),distancia:r+h};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
