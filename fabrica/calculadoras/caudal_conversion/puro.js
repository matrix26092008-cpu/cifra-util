/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/caudal_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={m3_s:1,m3_h:1/3600,l_s:0.001,l_min:1/60000,gpm_us:0.003785411784/60,gpm_imp:0.00454609/60,cfm:Math.pow(0.3048,3)/60};
var ORDEN=["m3_s","m3_h","l_s","l_min","gpm_us","gpm_imp","cfm"];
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
