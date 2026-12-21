/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coste_combustible_viaje_uk.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var L_GALON_IMP=4.54609;
function detalle(e){
  var d=num(e.distancia_mi),c=num(e.consumo_mpg),p=num(e.precio_litro),n=(e.personas===undefined||e.personas==='')?1:num(e.personas);
  if(!(d>0&&d<=60000))return {error:'distancia_mi'};
  if(!(c>0&&c<=500))return {error:'consumo_mpg'};
  if(!(p>=0&&p<=20))return {error:'precio_litro'};
  if(!(n>=1&&n<=100&&n===Math.floor(n)))return {error:'personas'};
  var g=d/c,l=g*L_GALON_IMP,t=l*p;
  return {galones:g,litros:l,coste:t,coste_persona:t/n,coste_milla:t/d,
    sensibilidad:[0.8,0.9,1,1.1,1.2].map(function(f){return {factor:f,consumo:c*f,coste:d/(c*f)*L_GALON_IMP*p};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.coste;}
