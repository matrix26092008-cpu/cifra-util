/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/emisiones_co2_trayecto.py.
   Factores en kg CO2e por km, año 2025: MITECO, Factores de emisión 2007-2025 (V6), «3. Vehículos y maquinaria», opción A.2. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var FACTORES=[['turismo_gasolina',0.183],['turismo_gasoleo',0.159],['turismo_glp',0.186],['turismo_gnc',0.181],['furgoneta_gasolina',0.238],
  ['furgoneta_gasoleo',0.243],['motocicleta',0.099],['ciclomotor',0.058],['camion_gasoleo',0.768],['autobus_gasoleo',0.981]];
function factorDe(v){for(var i=0;i<FACTORES.length;i++)if(FACTORES[i][0]===v)return FACTORES[i][1];return null;}
function detalle(e){
  var f=factorDe(e.vehiculo),d=num(e.distancia_km),o=num(e.ocupantes);
  if(f===null)return {error:'vehiculo'};
  if(!(d>0&&d<=20000))return {error:'distancia_km'};
  if(e.trayecto!=='ida'&&e.trayecto!=='ida_vuelta')return {error:'trayecto'};
  if(!(o>=1&&o<=60&&o===Math.floor(o)))return {error:'ocupantes'};
  var km=d*(e.trayecto==='ida_vuelta'?2:1),kg=f*km;
  return {factor:f,km_totales:km,kg_total:kg,kg_persona:kg/o,g_km_persona:f*1000/o,
    tabla:FACTORES.map(function(p){return {vehiculo:p[0],factor:p[1],kg:p[1]*km};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kg_total;}
