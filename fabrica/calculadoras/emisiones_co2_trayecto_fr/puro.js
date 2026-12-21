/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/emisiones_co2_trayecto_fr.py.
   Factores en kgCO2e por km, valor 2026: ADEME, Base Carbone® V23.6 (data.ademe.fr), elementos 43791, 43779 y 43782. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var FACTORES=[['voiture_moyenne',0.256],['moto_250',0.087],['moto_plus_250',0.217]];
function factorDe(v){for(var i=0;i<FACTORES.length;i++)if(FACTORES[i][0]===v)return FACTORES[i][1];return null;}
function detalle(e){
  var f=factorDe(e.vehiculo),d=num(e.distancia_km),o=num(e.ocupantes);
  if(f===null)return {error:'vehiculo'};
  if(!(d>0&&d<=20000))return {error:'distancia_km'};
  if(e.trayecto!=='ida'&&e.trayecto!=='ida_vuelta')return {error:'trayecto'};
  if(!(o>=1&&o<=9&&o===Math.floor(o)))return {error:'ocupantes'};
  var km=d*(e.trayecto==='ida_vuelta'?2:1),kg=f*km;
  return {factor:f,km_totales:km,kg_total:kg,kg_persona:kg/o,
    tabla:FACTORES.map(function(p){return {vehiculo:p[0],factor:p[1],kg:p[1]*km};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kg_total;}
