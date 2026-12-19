/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/interes_simple.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var c=num(e.capital),t=num(e.tipo),a=num(e.anios);
  if(!(c>0&&c<=50000000))return {error:'capital'};
  if(!(t>=0&&t<=100))return {error:'tipo'};
  if(!(a>=1&&a<=50&&a===Math.floor(a)))return {error:'anios'};
  var anual=c*t/100,tabla=[];
  for(var k=1;k<=a;k++)tabla.push({anio:k,interes_acum:anual*k,saldo:c+anual*k});
  return {interes_anual:anual,interes_total:anual*a,capital_final:c+anual*a,anual:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.interes_total;}
