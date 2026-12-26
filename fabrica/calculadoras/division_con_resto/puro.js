/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/division_con_resto.py */
function entDr(x,min){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&v>=min&&v<=1000000000?v:NaN;
}
function detalle(e){
  var a=entDr(e.dividendo,0);if(isNaN(a))return {error:'dividendo'};
  var b=entDr(e.divisor,1);if(isNaN(b))return {error:'divisor'};
  var r=a%b,q=(a-r)/b,n=a*2000000+b,m=(n-n%(2*b))/(2*b);
  return {cociente:q,resto:r,comprobacion:b*q+r,decimal:m/1000000,decimal_exacto:(a*1000000)%b===0,exacta:r===0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cociente;}
