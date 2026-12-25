/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/aceleracion_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
var FACTOR={m_s2:1,km_h_s:1/3.6,ft_s2:0.3048,g:9.80665,Gal:0.01};
var ORDEN=["m_s2","km_h_s","ft_s2","g","Gal"];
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
