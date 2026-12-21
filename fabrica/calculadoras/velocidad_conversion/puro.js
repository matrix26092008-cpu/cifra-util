/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/velocidad_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={kmh:1000/3600,mph:1609.344/3600,ms:1,kn:1852/3600};
var ORDEN=["kmh", "mph", "ms", "kn"];
function detalle(e){
  if(typeof e.de!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.de))return {error:'de'};
  if(typeof e.a!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.a))return {error:'a'};
  var v=vacioCv(e.valor)||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!isFinite(v)||v<0||v>1e9)return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
