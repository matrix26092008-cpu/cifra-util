/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/velocidad_angular_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={rpm:1/60,rad_s:1/(2*Math.PI),deg_s:1/360,hz:1};
var ORDEN=["rpm","rad_s","deg_s","hz"];
var LIMITE=1e12;
function numero(x){return vacio(x)||typeof x==='boolean'?NaN:Number(x);}
function detalle(e){
  if(typeof e.de!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.de))return {error:'de'};
  if(typeof e.a!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.a))return {error:'a'};
  var v=numero(e.valor);
  if(!isFinite(v)||Math.abs(v)>LIMITE)return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
