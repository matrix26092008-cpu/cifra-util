/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/salario_hora_anual.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var SEMANAS=52;
function detalle(e){
  var u=e.unidad,i=num(e.importe),h=num(e.horas_semana),p=num(e.pagas);
  if(!(u==='hora'||u==='mes'||u==='anio'))return {error:'unidad'};
  if(!(i>0&&i<=10000000))return {error:'importe'};
  if(!(h>0&&h<=80))return {error:'horas_semana'};
  if(!(p>=12&&p<=16&&p===Math.floor(p)))return {error:'pagas'};
  var ha=h*SEMANAS,a=u==='hora'?i*ha:(u==='mes'?i*p:i);
  return {anual:a,hora:a/ha,paga:a/p,mensual_prorrateado:a/12,semana:a/SEMANAS,horas_anio:ha};
}
function calcular(e){var d=detalle(e);return d.error?null:d.anual;}
