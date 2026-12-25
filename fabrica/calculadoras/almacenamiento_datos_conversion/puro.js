/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/almacenamiento_datos_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={bit:0.125,B:1,kB:1e3,MB:1e6,GB:1e9,TB:1e12,KiB:1024,MiB:1048576,GiB:1073741824,TiB:1099511627776};
var ORDEN=["bit","B","kB","MB","GB","TB","KiB","MiB","GiB","TiB"];
var LIMITE=1e15;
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
