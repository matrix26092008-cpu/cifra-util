/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/crecimiento_exponencial.py. */
function numExp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&v>=0)?v:NaN;
}
function detalle(e){
  var tipo=e.tipo===undefined?'crece':e.tipo;
  if(tipo!=='crece'&&tipo!=='decrece')return {error:'tipo'};
  var n0=numExp(e.n0);if(!(n0>0&&n0<=1e15))return {error:'n0'};
  var r=numExp(e.r);if(isNaN(r)||(tipo==='crece'&&r>1000)||(tipo==='decrece'&&r>=100))return {error:'r'};
  var t=numExp(e.t);if(isNaN(t)||t>1000)return {error:'t'};
  var paso=Math.log1p(tipo==='crece'?r/100:-r/100);
  if(Math.log(n0)+t*paso>Math.log(1e300))return {error:'grande'};
  var factor=tipo==='crece'?1+r/100:1-r/100,m=Math.pow(factor,t),n=n0*m;
  return {resultado:n,cambio:n-n0,factor:factor,multiplicador:m,tiempo:r>0?Math.log(2)/Math.abs(paso):null};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
