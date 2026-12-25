/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/vo2max_cooper.py
   VO2máx = (distancia en metros − 504,9) / 44,73 (Cooper, JAMA 1968; 203(3):201-204). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var M_POR_MILLA=1609.344;
function detalle(e){
  var mi=e.distancia_mi!==undefined&&e.distancia_mi!==null;
  var d=mi?num(e.distancia_mi)*M_POR_MILLA:num(e.distancia_m);
  if(!(d>=600&&d<=4500))return {error:'distancia'};
  var v=(d-504.9)/44.73;
  return {vo2max:v,met:v/3.5,distancia_m:d,velocidad_kmh:d/200};
}
function calcular(e){var d=detalle(e);return d.error?null:d.vo2max;}
