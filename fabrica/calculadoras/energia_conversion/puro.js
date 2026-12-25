/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/energia_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={J:1,kJ:1000,Wh:3600,kWh:3600000,cal:4.184,kcal:4184,BTU:1055.05585262,therm:105506000,therm_us:105480400};
var ORDEN=["J", "kJ", "Wh", "kWh", "cal", "kcal", "BTU", "therm", "therm_us"];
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
