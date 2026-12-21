/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/presion_neumaticos_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={bar:100000,kpa:1000,psi:0.45359237*9.80665/(0.0254*0.0254)};
var ORDEN=["bar", "kpa", "psi"];
function detalle(e){
  if(typeof e.de!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.de))return {error:'de'};
  if(typeof e.a!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.a))return {error:'a'};
  var v=vacioCv(e.valor)||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!isFinite(v)||v<0||v>1e6)return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
