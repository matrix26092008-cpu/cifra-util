/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coste_combustible_viaje_us.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}

function detalle(e){
  var d=num(e.distancia_mi),c=num(e.consumo_mpg),p=num(e.precio_galon),n=(e.personas===undefined||e.personas==='')?1:num(e.personas);
  if(!(d>0&&d<=60000))return {error:'distancia_mi'};
  if(!(c>0&&c<=500))return {error:'consumo_mpg'};
  if(!(p>=0&&p<=80))return {error:'precio_galon'};
  if(!(n>=1&&n<=100&&n===Math.floor(n)))return {error:'personas'};
  var g=d/c,t=g*p;
  return {galones:g,coste:t,coste_persona:t/n,coste_milla:t/d,
    sensibilidad:[0.8,0.9,1,1.1,1.2].map(function(f){return {factor:f,consumo:c*f,coste:d/(c*f)*p};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.coste;}
