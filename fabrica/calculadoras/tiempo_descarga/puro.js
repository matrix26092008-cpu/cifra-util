/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tiempo_descarga.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var BYTES={MB:1e6,GB:1e9,TB:1e12,MiB:1048576,GiB:1073741824};
var BITS_S={'Mbit/s':1e6,'Gbit/s':1e9,'MB/s':8e6};
var VELOCIDADES_TABLA=[10,50,100,300,600,1000];
function detalle(e){
  var t=num(e.tamano),v=num(e.velocidad),f=(e.eficiencia===undefined||e.eficiencia==='')?100:num(e.eficiencia);
  if(!(t>0&&t<=1e6)||!BYTES.hasOwnProperty(e.unidad_tamano))return {error:'tamano'};
  if(!(v>0&&v<=1e6)||!BITS_S.hasOwnProperty(e.unidad_velocidad))return {error:'velocidad'};
  if(!(f>=1&&f<=100))return {error:'eficiencia'};
  var bits=t*BYTES[e.unidad_tamano]*8,bps=v*BITS_S[e.unidad_velocidad]*f/100,s=bits/bps;
  return {segundos:s,horas:s/3600,minutos:s/60,velocidad_efectiva_mb_s:bps/8/1e6,velocidad_efectiva_mbit_s:bps/1e6,
    tabla:VELOCIDADES_TABLA.map(function(m){return {mbit_s:m,segundos:bits/(m*1e6*f/100)};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.segundos;}
