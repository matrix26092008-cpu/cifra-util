/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/iluminancia_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
function numero(x){return vacio(x)||typeof x==='boolean'?NaN:Number(x);}
var propio=function(o,k){return typeof k==='string'&&Object.prototype.hasOwnProperty.call(o,k);};
var FACTOR={lx:1,klx:1000,fc:1/(0.3048*0.3048),ph:10000};
var ORDEN=["lx","klx","fc","ph"];
var LIMITE=1e12;
function detalle(e){
  if(!propio(FACTOR,e.de))return {error:'de'};
  if(!propio(FACTOR,e.a))return {error:'a'};
  var v=numero(e.valor);
  if(!isFinite(v)||v<0||v>LIMITE)return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
