/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/consumo_electrico.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var PERIODOS=[['dia',1],['semana',7],['mes',30],['anio',365]];
function detalle(e){
  var p=num(e.potencia_w),h=num(e.horas_dia),d=num(e.dias),c=num(e.precio_kwh);
  if(!(p>0&&p<=100000))return {error:'potencia_w'};
  if(!(h>=0&&h<=24))return {error:'horas_dia'};
  if(!(d>=1&&d<=3650&&d===Math.floor(d)))return {error:'dias'};
  if(!(c>=0&&c<=10))return {error:'precio_kwh'};
  var kd=p*h/1000,k=kd*d;
  return {kwh:k,coste:k*c,kwh_dia:kd,coste_dia:kd*c,coste_hora:p/1000*c,
    periodos:PERIODOS.map(function(r){return {id:r[0],dias:r[1],kwh:kd*r[1],coste:kd*r[1]*c};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kwh;}
