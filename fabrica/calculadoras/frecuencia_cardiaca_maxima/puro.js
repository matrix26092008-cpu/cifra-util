/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/frecuencia_cardiaca_maxima.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var INTENSIDADES=[50,60,70,80,90];
function detalle(e){
  var ed=num(e.edad),r=num(e.fc_reposo);
  if(!(ed>=18&&ed<=90&&ed===Math.floor(ed)))return {error:'edad'};
  if(!(r>=30&&r<=120))return {error:'fc_reposo'};
  var m=208-0.7*ed;
  if(!(r<m))return {error:'fc_reposo_alto'};
  var res=m-r,d={fcmax:m,reserva:res};
  INTENSIDADES.forEach(function(p){d['p'+p]=r+p/100*res;});
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.fcmax;}
