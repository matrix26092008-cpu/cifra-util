/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/periodo_pendulo.py. */
function numPe(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=1e-6&&n<=1e9?n:NaN;
}
function detalle(e){
  var modo=e.modo;if(['T','L','g'].indexOf(modo)<0)return {error:'modo'};
  var L,P,g,res;
  if(modo==='T'){
    L=numPe(e.L);if(isNaN(L))return {error:'L'};
    g=numPe(e.g);if(isNaN(g))return {error:'g'};
    P=2*Math.PI*Math.sqrt(L/g);res=P;
  }else if(modo==='L'){
    P=numPe(e.T);if(isNaN(P))return {error:'T'};
    g=numPe(e.g);if(isNaN(g))return {error:'g'};
    L=g*Math.pow(P/(2*Math.PI),2);res=L;
  }else{
    L=numPe(e.L);if(isNaN(L))return {error:'L'};
    P=numPe(e.T);if(isNaN(P))return {error:'T'};
    g=L*Math.pow(2*Math.PI/P,2);res=g;
  }
  return {resultado:res,L:L,T:P,g:g,f:1/P};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
