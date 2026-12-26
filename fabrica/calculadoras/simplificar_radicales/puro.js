/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/simplificar_radicales.py */
function entIn(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&v>=lo&&v<=hi?v:null;
}
function factorizar(n){
  var f=[],p=2,e;
  while(p*p<=n){e=0;while(n%p===0){n/=p;e++;}if(e)f.push([p,e]);p++;}
  if(n>1)f.push([n,1]);
  return f;
}
function detalle(x){
  var a=entIn(x.a===undefined?1:x.a,-10000,10000);if(a===null||a===0)return {error:'a'};
  var n=entIn(x.n,1,1e9);if(n===null)return {error:'n'};
  var f=factorizar(n),m=1,r=1;
  f.forEach(function(q){m*=Math.pow(q[0],Math.floor(q[1]/2));r*=Math.pow(q[0],q[1]%2);});
  return {fuera:a*m,dentro:r,factor:m,cuadrado:m*m,valor:a*Math.sqrt(n),simplificable:m>1,exacta:r===1,factores:f};
}
function calcular(x){var d=detalle(x);return d.error?null:d.fuera;}
