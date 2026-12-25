/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ph_concentracion.py. */
function numPh(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=lo&&n<=hi?n:NaN;
}
function detalle(e){
  var m=e.modo;if(m!=='h'&&m!=='ph')return {error:'modo'};
  var H,P;
  if(m==='h'){H=numPh(e.h,1e-16,100);if(isNaN(H))return {error:'h'};P=-Math.log10(H);}
  else{P=numPh(e.ph,-2,16);if(isNaN(P))return {error:'ph'};H=Math.pow(10,-P);}
  var K=numPh(e.pkw===undefined||e.pkw===null?14:e.pkw,11,15);if(isNaN(K))return {error:'pkw'};
  var q=K-P;
  return {ph:P,h:H,poh:q,oh:Math.pow(10,-q),resultado:m==='h'?P:H};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
