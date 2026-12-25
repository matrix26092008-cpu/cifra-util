/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/densidad_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={kg_m3:1,g_cm3:1000,kg_l:1000,lb_ft3:0.45359237/Math.pow(0.3048,3),lb_in3:0.45359237/Math.pow(0.0254,3),lb_gal_us:0.45359237/0.003785411784,lb_gal_imp:0.45359237/0.00454609};
var ORDEN=["kg_m3","g_cm3","kg_l","lb_ft3","lb_in3","lb_gal_us","lb_gal_imp"];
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
