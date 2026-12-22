/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/actividad_fisica_semanal.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var m=num(e.moderado),v=num(e.vigoroso),f=num(e.fuerza);
  if(!(m>=0&&m<=5000))return {error:'moderado'};
  if(!(v>=0&&v<=3000))return {error:'vigoroso'};
  if(!(f>=0&&f<=7&&f===Math.floor(f)))return {error:'fuerza'};
  var q=m+2*v;
  return {equivalentes:q,porcentaje:q/150*100,faltan:Math.max(0,150-q),categoria:q<150?0:q<=300?1:2,cumple_fuerza:f>=2?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.equivalentes;}
