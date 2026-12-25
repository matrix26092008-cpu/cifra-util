/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/fuerza_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={N:1,kN:1000,kgf:9.80665,lbf:0.45359237*9.80665,dyn:1e-5};
var ORDEN=["N","kN","kgf","lbf","dyn"];
var LIMITE=1e12;
function numero(x){return vacio(x)||typeof x==='boolean'?NaN:Number(x);}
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
