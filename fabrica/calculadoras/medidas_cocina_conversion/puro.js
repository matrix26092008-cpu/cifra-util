/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/medidas_cocina_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var GAL=3785.411784;
var FACTOR={ml:1,l:1000,cup:GAL/16,cup_fda:240,tbsp:GAL/256,tbsp_fda:15,tsp:GAL/768,tsp_fda:5,floz:GAL/128,floz_uk:568.26125/20,pt:GAL/8,pt_uk:568.26125};
var ORDEN=["ml", "l", "cup", "cup_fda", "tbsp", "tbsp_fda", "tsp", "tsp_fda", "floz", "floz_uk", "pt", "pt_uk"];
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
