/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/calorias_actividad.py.
   kcal = MET × peso (kg) × horas. MET y códigos: 2024 Adult Compendium of Physical Activities (Herrmann et al., J Sport Health Sci 2024;13(1):6-12). */
function num(x){return (x===""||x===null||x===undefined)?NaN:Number(x);}
var ACTIVIDADES=[
  ["caminar","17152",2.8],
  ["caminar","17190",3.8],
  ["caminar","17200",4.8],
  ["caminar","17220",5.5],
  ["caminar","17080",6.0],
  ["correr","12028",6.5],
  ["correr","12030",8.5],
  ["correr","12050",9.3],
  ["correr","12070",11.0],
  ["correr","12090",12.0],
  ["correr","12020",7.5],
  ["bici","01010",4.0],
  ["bici","01020",6.8],
  ["bici","01030",8.0],
  ["bici","01040",10.0],
  ["bici","01200",6.8],
  ["agua","18240",5.8],
  ["agua","18230",9.8],
  ["agua","18310",6.0],
  ["agua","18265",5.3],
  ["gimnasio","02150",2.3],
  ["gimnasio","02105",2.8],
  ["gimnasio","02054",3.5],
  ["gimnasio","02050",6.0],
  ["gimnasio","02035",5.0],
  ["gimnasio","02048",5.0],
  ["gimnasio","02000",7.3],
  ["gimnasio","02022",3.8],
  ["baile","03090",4.8],
  ["baile","03033",5.0],
  ["baile","03042",6.0],
  ["deporte","15610",7.0],
  ["deporte","15605",9.5],
  ["deporte","15675",6.8],
  ["deporte","15690",8.0],
  ["deporte","15685",4.5],
  ["deporte","15055",7.5],
  ["deporte","15030",5.5],
  ["deporte","15660",4.0],
  ["deporte","15720",3.0],
  ["deporte","15265",4.3],
  ["hogar","05043",3.0],
  ["hogar","05030",3.3],
  ["hogar","05049",3.5],
  ["hogar","08066",2.0],
  ["hogar","08095",5.5]
];
function metDe(c){for(var i=0;i<ACTIVIDADES.length;i++)if(ACTIVIDADES[i][1]===String(c))return ACTIVIDADES[i][2];return null;}
function detalle(e){
  var met=metDe(e.actividad),peso=(e.peso_kg===undefined&&e.peso_lb!==undefined)?num(e.peso_lb)*0.45359237:num(e.peso_kg),min=num(e.minutos);
  if(met===null)return {error:'actividad'};
  if(!(peso>=20&&peso<=300))return {error:'peso_kg'};
  if(!(min>=1&&min<=1440))return {error:'minutos'};
  var h=min/60;
  return {kcal:met*peso*h,met:met,kcal_hora:met*peso,horas:h};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kcal;}
