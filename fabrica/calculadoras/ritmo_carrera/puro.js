/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ritmo_carrera.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var EXPONENTE=1.06,KM_MI=1.609344;
var DISTANCIAS=[['5 km',5],['10 km',10],['media',21.0975],['maratón',42.195]];
function detalle(e){
  var d1=num(e.distancia_km),h=num(e.horas),m=num(e.minutos),s=num(e.segundos),d2=num(e.distancia_objetivo_km);
  if(e.distancia_mi!==undefined&&e.distancia_mi!==null)d1=num(e.distancia_mi)*KM_MI;
  if(e.distancia_objetivo_mi!==undefined&&e.distancia_objetivo_mi!==null)d2=num(e.distancia_objetivo_mi)*KM_MI;
  if(!(d1>=0.1&&d1<=200))return {error:'distancia_km'};
  if(!(h>=0&&h<=99))return {error:'horas'};
  if(!(m>=0&&m<60))return {error:'minutos'};
  if(!(s>=0&&s<60))return {error:'segundos'};
  var t1=h*3600+m*60+s;
  if(!(t1>0))return {error:'tiempo'};
  if(!(d2>=0.1&&d2<=200))return {error:'distancia_objetivo_km'};
  var t2=t1*Math.pow(d2/d1,EXPONENTE);
  return {tiempo_s:t1,ritmo_s_km:t1/d1,velocidad_kmh:d1/(t1/3600),pred_tiempo_s:t2,pred_tiempo_min:t2/60,
    pred_ritmo_s_km:t2/d2,pred_velocidad_kmh:d2/(t2/3600),
    ritmo_s_mi:t1/d1*KM_MI,velocidad_mph:d1/(t1/3600)/KM_MI,pred_ritmo_s_mi:t2/d2*KM_MI,pred_velocidad_mph:d2/(t2/3600)/KM_MI,
    tabla:DISTANCIAS.map(function(r){var t=t1*Math.pow(r[1]/d1,EXPONENTE);return {nombre:r[0],km:r[1],tiempo_s:t,ritmo_s_km:t/r[1],ritmo_s_mi:t/r[1]*KM_MI};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.pred_tiempo_min;}
