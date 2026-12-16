/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coste_combustible_viaje.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var d=num(e.distancia_km),c=num(e.consumo_l100),p=num(e.precio_litro),n=(e.personas===undefined||e.personas==='')?1:num(e.personas);
  if(!(d>0&&d<=100000))return {error:'distancia_km'};
  if(!(c>0&&c<=100))return {error:'consumo_l100'};
  if(!(p>=0&&p<=20))return {error:'precio_litro'};
  if(!(n>=1&&n<=100&&n===Math.floor(n)))return {error:'personas'};
  var l=d*c/100,t=l*p;
  return {litros:l,coste:t,coste_persona:t/n,coste_km:t/d,
    sensibilidad:[0.8,0.9,1,1.1,1.2].map(function(f){return {factor:f,consumo:c*f,coste:l*f*p};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.coste;}
