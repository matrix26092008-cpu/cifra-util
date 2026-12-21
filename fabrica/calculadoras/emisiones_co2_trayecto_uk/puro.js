/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/emisiones_co2_trayecto_uk.py.
   Factores en kg CO2e por milla, año 2026: DESNZ y Defra, UK Government GHG Conversion Factors for Company Reporting 2026 (full set), hojas «Passenger vehicles» y «Delivery vehicles». */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var FACTORES=[['car_petrol',0.25993],['car_diesel',0.27786],['car_hybrid',0.20857],['car_lpg',0.31468],['car_cng',0.27865],['van_petrol',0.33643],['van_diesel',0.41386],['motorbike',0.18293]];
function factorDe(v){for(var i=0;i<FACTORES.length;i++)if(FACTORES[i][0]===v)return FACTORES[i][1];return null;}
function detalle(e){
  var f=factorDe(e.vehiculo),d=num(e.distancia_mi),o=num(e.ocupantes);
  if(f===null)return {error:'vehiculo'};
  if(!(d>0&&d<=12000))return {error:'distancia_mi'};
  if(e.trayecto!=='ida'&&e.trayecto!=='ida_vuelta')return {error:'trayecto'};
  if(!(o>=1&&o<=9&&o===Math.floor(o)))return {error:'ocupantes'};
  var km=d*(e.trayecto==='ida_vuelta'?2:1),kg=f*km;
  return {factor:f,km_totales:km,kg_total:kg,kg_persona:kg/o,
    tabla:FACTORES.map(function(p){return {vehiculo:p[0],factor:p[1],kg:p[1]*km};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kg_total;}
