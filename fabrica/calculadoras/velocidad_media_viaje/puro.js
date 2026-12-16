/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/velocidad_media_viaje.py.
   Paradas según la recomendación de la DGT: descansar cada 2 horas o 200 km (lo que ocurra antes). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function vacio(x){return x===''||x===null||x===undefined;}
function detalle(e){
  var modo=e.modo,dist=num(e.distancia_km),par=vacio(e.minutos_parada)?0:num(e.minutos_parada),tH,v;
  if(modo!=='tiempo'&&modo!=='velocidad')return {error:'modo'};
  if(!(dist>0&&dist<=20000))return {error:'distancia_km'};
  if(!(par>=0&&par<=240))return {error:'minutos_parada'};
  if(modo==='tiempo'){
    v=num(e.velocidad_kmh);
    if(!(v>=1&&v<=300))return {error:'velocidad_kmh'};
    tH=dist/v;
  }else{
    var h=vacio(e.horas)?0:num(e.horas),m=vacio(e.minutos)?0:num(e.minutos);
    if(!(h>=0&&h<=999&&m>=0&&m<60))return {error:'tiempo'};
    tH=h+m/60;if(!(tH>0))return {error:'tiempo'};
    v=dist/tH;if(!(v>=1&&v<=300))return {error:'velocidad_kmh'};
  }
  var tramos=Math.max(1,Math.ceil(Math.max(tH/2,dist/200)-1e-9)),paradas=tramos-1,tMin=tH*60;
  return {tiempo_min:tMin,velocidad_kmh:v,paradas:paradas,tramos:tramos,tiempo_paradas_min:paradas*par,tiempo_total_min:tMin+paradas*par,
    tramo_min:tMin/tramos,tramo_km:dist/tramos};
}
function calcular(e){var d=detalle(e);return d.error?null:(e.modo==='tiempo'?d.tiempo_min:d.velocidad_kmh);}
