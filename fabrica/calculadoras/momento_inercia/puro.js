/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/momento_inercia.py. */
var COEF_I={punto:1,varilla_centro:1/12,varilla_extremo:1/3,disco:0.5,esfera:0.4};
function numInercia(v){
  if(v===''||v===null||v===undefined||typeof v==='boolean')return null;
  v=Number(v);return isFinite(v)&&v>0&&v<=1e6?v:null;
}
function detalle(e){
  var forma=e.forma===undefined?'disco':e.forma;
  if(!Object.prototype.hasOwnProperty.call(COEF_I,forma))return {error:'forma'};
  var m=numInercia(e.m);if(m===null)return {error:'m'};
  var d=numInercia(e.d);if(d===null)return {error:'d'};
  var k=COEF_I[forma];
  return {i:k*m*d*d,k:k};
}
function calcular(e){var r=detalle(e);return r.error?null:r.i;}
