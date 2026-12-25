/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/desintegracion_radiactiva.py. */
function numDr(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function detalle(e){
  var modo=e.modo||'restante';
  if(modo!=='restante'&&modo!=='tiempo')return {error:'modo'};
  var n0=numDr(e.n0);if(!(n0>0&&n0<=1e30))return {error:'n0'};
  var T=numDr(e.semivida);if(!(T>0&&T<=1e18))return {error:'semivida'};
  var n,t,vidas;
  if(modo==='restante'){
    t=numDr(e.t);if(!(t>=0&&t<=1e18))return {error:'t'};
    vidas=t/T;n=n0*Math.pow(0.5,vidas);
  }else{
    n=numDr(e.n);if(!(n>0&&n<=n0))return {error:'n'};
    vidas=Math.log2(n0/n);t=T*vidas;
  }
  return {n:n,t:t,des:n0-n,pct:n/n0*100,vidas:vidas,lambda:Math.LN2/T,n0:n0,semivida:T,modo:modo};
}
function calcular(e){var d=detalle(e);return d.error?null:(d.modo==='restante'?d.n:d.t);}
