/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/electrolisis_faraday.py. F: NIST, CODATA 2022. */
var F_CONST=96485.33212;
function numVal(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=1e-9&&v<=1e9?v:NaN;
}
function detalle(e){
  var mm=numVal(e.mm);if(isNaN(mm))return {error:'mm'};
  var z=numVal(e.z);if(isNaN(z)||z!==Math.floor(z)||z<1||z>10)return {error:'z'};
  var i=numVal(e.i);if(isNaN(i))return {error:'i'};
  var t=numVal(e.t);if(isNaN(t))return {error:'t'};
  var q=i*t*60,ne=q/F_CONST,n=ne/z,m=n*mm;
  return {m:m,q:q,ne:ne,n:n,resultado:m};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
