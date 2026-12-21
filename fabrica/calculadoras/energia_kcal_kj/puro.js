/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/energia_kcal_kj.py */
function vacioEn(x){return x===''||x===null||x===undefined;}
var FACTOR={kcal:4184,kj:1000,kwh:3600000};
var ORDEN=["kcal", "kj", "kwh"];
var LIMITE=1e12;
function numero(x){return vacioEn(x)||typeof x==='boolean'?NaN:Number(x);}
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
