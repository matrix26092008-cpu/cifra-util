/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/horas_trabajadas.py.
   Si la salida es anterior a la entrada, la jornada cruza la medianoche. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function minutos(t){var m=/^([01]?[0-9]|2[0-3]):([0-5][0-9])$/.exec(typeof t==='string'?t:'');return m?(+m[1])*60+(+m[2]):null;}
function detalle(e){
  var ini=minutos(e.entrada),fin=minutos(e.salida),d=vacio(e.descanso_min)?0:num(e.descanso_min),n=num(e.dias_semana);
  if(ini===null)return {error:'entrada'};
  if(fin===null||fin===ini)return {error:'salida'};
  if(!(d>=0&&d<=600))return {error:'descanso_min'};
  if(!(n>=1&&n<=7&&n===Math.floor(n)))return {error:'dias_semana'};
  var bruto=((fin-ini)%1440+1440)%1440,neto=bruto-d;
  if(!(neto>0))return {error:'descanso_min'};
  var h=neto/60;
  return {bruto_min:bruto,minutos_dia:neto,horas_dia:h,horas_semana:h*n,supera_9_h:h>9,supera_40_h:h*n>40};
}
function vacio(x){return x===''||x===null||x===undefined;}
function calcular(e){var d=detalle(e);return d.error?null:d.horas_dia;}
