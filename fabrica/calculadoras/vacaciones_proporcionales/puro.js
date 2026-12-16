/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/vacaciones_proporcionales.py.
   generadas = días_anuales · días_trabajados / días_del_año (365 o 366). Mínimo del art. 38.1 ET: 30 días naturales. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function bisiesto(a){return (a%4===0&&a%100!==0)||a%400===0;}
function detalle(e){
  var dt=num(e.dias_trabajados),anio=num(e.anio),da=(e.dias_anuales===''||e.dias_anuales===null||e.dias_anuales===undefined)?30:num(e.dias_anuales),
    dd=(e.dias_disfrutados===''||e.dias_disfrutados===null||e.dias_disfrutados===undefined)?0:num(e.dias_disfrutados);
  if(!(anio===Math.floor(anio)&&anio>=2000&&anio<=2100))return {error:'anio'};
  var dias=bisiesto(anio)?366:365;
  if(!(dt>0&&dt<=dias))return {error:'dias_trabajados'};
  if(!(da>=30&&da<=90))return {error:'dias_anuales'};
  if(!(dd>=0&&dd<=da))return {error:'dias_disfrutados'};
  var gen=da*dt/dias;
  return {generadas:gen,dias_anio:dias,pendientes:gen-dd,proporcion_pct:dt/dias*100,minimo_legal_proporcional:30*dt/dias,dias_anuales:da,disfrutados:dd};
}
function calcular(e){var d=detalle(e);return d.error?null:d.generadas;}
