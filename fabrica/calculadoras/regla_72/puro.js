/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/regla_72.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var TABLA=[1,2,3,4,5,6,7,8,9,10,12,15,20];
function exacto(r){return Math.log(2)/Math.log1p(r/100);}
function detalle(e){
  var r=num(e.tasa);
  if(!(r>0&&r<=100))return {error:'tasa'};
  var a=72/r,x=exacto(r);
  return {aproximado:a,exacto:x,diferencia:a-x,tabla:TABLA.map(function(t){return {tasa:t,aproximado:72/t,exacto:exacto(t)};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.aproximado;}
