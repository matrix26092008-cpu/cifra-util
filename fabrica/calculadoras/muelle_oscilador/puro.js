/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/muelle_oscilador.py. */
function numMu(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=1e-6&&n<=1e9?n:NaN;
}
function detalle(e){
  var modo=e.modo;if(['T','m','k'].indexOf(modo)<0)return {error:'modo'};
  var m,k,P,res;
  if(modo==='T'){
    m=numMu(e.m);if(isNaN(m))return {error:'m'};
    k=numMu(e.k);if(isNaN(k))return {error:'k'};
    P=2*Math.PI*Math.sqrt(m/k);res=P;
  }else if(modo==='m'){
    P=numMu(e.T);if(isNaN(P))return {error:'T'};
    k=numMu(e.k);if(isNaN(k))return {error:'k'};
    m=k*Math.pow(P/(2*Math.PI),2);res=m;
  }else{
    m=numMu(e.m);if(isNaN(m))return {error:'m'};
    P=numMu(e.T);if(isNaN(P))return {error:'T'};
    k=m*Math.pow(2*Math.PI/P,2);res=k;
  }
  return {resultado:res,m:m,k:k,T:P,f:1/P,w:2*Math.PI/P};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
