/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/superficie_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={m2:1,ha:10000,km2:1000000,ft2:0.3048*0.3048,yd2:0.9144*0.9144,ac:4840*0.9144*0.9144,mi2:1609.344*1609.344};
var ORDEN=["m2", "ha", "km2", "ft2", "yd2", "ac", "mi2"];
var LIMITE=1e12;
function numero(x){return vacioCv(x)||typeof x==='boolean'?NaN:Number(x);}
function detalle(e){
  if(typeof e.de!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.de))return {error:'de'};
  if(typeof e.a!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.a))return {error:'a'};
  var v=numero(e.valor);
  if(!isFinite(v)||v<0||v>LIMITE)return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
