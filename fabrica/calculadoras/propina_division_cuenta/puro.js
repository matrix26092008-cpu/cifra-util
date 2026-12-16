/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/propina_division_cuenta.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var TABLA=[0,5,10,15,20];
function detalle(e){
  var c=num(e.cuenta),p=num(e.propina_pct),n=num(e.personas);
  if(!(c>0&&c<=1e7))return {error:'cuenta'};
  if(!(p>=0&&p<=100))return {error:'propina_pct'};
  if(!(n>=1&&n<=1000&&n===Math.floor(n)))return {error:'personas'};
  var pr=c*p/100,t=c+pr;
  return {propina:pr,total:t,por_persona:t/n,propina_por_persona:pr/n,cuenta_por_persona:c/n,
    tabla:TABLA.map(function(q){var qp=c*q/100,qt=c+qp;return {pct:q,propina:qp,total:qt,por_persona:qt/n};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.total;}
