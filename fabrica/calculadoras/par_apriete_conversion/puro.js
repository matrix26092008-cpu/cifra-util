/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/par_apriete_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={Nm:1,kgfm:9.80665,lbfft:0.45359237*9.80665*0.3048,lbfin:0.45359237*9.80665*0.3048/12};
var ORDEN=["Nm", "kgfm", "lbfft", "lbfin"];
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
