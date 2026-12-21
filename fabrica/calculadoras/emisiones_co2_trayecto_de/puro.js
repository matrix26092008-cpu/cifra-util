/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/emisiones_co2_trayecto_de.py.
   Factores en g CO2e por kilómetro-persona, referencia 2024: Umweltbundesamt, Vergleich der durchschnittlichen Emissionen einzelner Verkehrsmittel im Personenverkehr (TREMOD 6.71B). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var FACTORES=[['pkw',164],['pkw_benzin',165],['pkw_diesel',175],['pkw_hybrid',111],['pkw_elektro',70],['bahn_fern',26],['bahn_nah',44],['bus_fern',30],['bus_nah',90],['strassenbahn',42],['flug_inland',290],['pedelec',3]];
function factorDe(v){for(var i=0;i<FACTORES.length;i++)if(FACTORES[i][0]===v)return FACTORES[i][1];return null;}
function detalle(e){
  var f=factorDe(e.modo),d=num(e.distancia_km);
  if(f===null)return {error:'modo'};
  if(!(d>0&&d<=10000))return {error:'distancia_km'};
  if(e.trayecto!=='ida'&&e.trayecto!=='ida_vuelta')return {error:'trayecto'};
  var km=d*(e.trayecto==='ida_vuelta'?2:1),kg=f*km/1000;
  return {factor:f,km_totales:km,kg_persona:kg,
    tabla:FACTORES.map(function(p){return {modo:p[0],factor:p[1],kg:p[1]*km/1000};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kg_persona;}
