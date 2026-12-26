/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/campo_magnetico_conversion.py */
var FAMILIAS={"induccion": ["T", "mT", "uT", "nT", "kG", "G", "mG", "gamma"]};
var FACTOR={T:1,mT:0.001,uT:0.000001,nT:1e-9,kG:0.1,G:0.0001,mG:1e-7,gamma:1e-9};
var DEFECTOS={"induccion": ["T", "G"]};
var LIMITE=1e12;
function familiaDe(u){for(var f in FAMILIAS)if(FAMILIAS[f].indexOf(u)>=0)return f;return null;}
function detalle(e){
  var f=familiaDe(e.de);
  if(!f)return {error:'de'};
  if(FAMILIAS[f].indexOf(e.a)<0)return {error:'a'};
  var v=e.valor===''||e.valor===null||e.valor===undefined||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!(v>=0&&v<=LIMITE))return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  FAMILIAS[f].forEach(function(u){todas[u]=base/FACTOR[u];});
  var r={resultado:todas[e.a],todas:todas};for(var k in todas)r[k]=todas[k];return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
