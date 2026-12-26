/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/viscosidad_conversion.py */
var FAMILIAS={"dinamica": ["Pa_s", "mPa_s", "P", "cP", "lbf_s_ft2", "lb_ft_s"], "cinematica": ["m2_s", "mm2_s", "St", "cSt", "ft2_s"]};
var FACTOR={Pa_s:1,mPa_s:0.001,P:0.1,cP:0.001,lbf_s_ft2:0.45359237*9.80665/(0.3048*0.3048),lb_ft_s:0.45359237/0.3048,m2_s:1,mm2_s:0.000001,St:0.0001,cSt:0.000001,ft2_s:0.3048*0.3048};
var DEFECTOS={"dinamica": ["P", "mPa_s"], "cinematica": ["St", "mm2_s"]};
var LIMITE=1e12;
function familiaDe(u){for(var f in FAMILIAS)if(FAMILIAS[f].indexOf(u)>=0)return f;return null;}
function detalle(e){
  var f=familiaDe(e.de);
  if(!f)return {error:'de'};
  if(FAMILIAS[f].indexOf(e.a)<0)return {error:'a'};
  var v=e.valor===''||e.valor===null||e.valor===undefined||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!(v>=0&&v<=LIMITE))return {error:'valor'};
  var base=v*FACTOR[e.de],todas={};
  FAMILIAS[f].forEach(function(u){todas[u]=base/FACTOR[u];});
  var r={resultado:todas[e.a],todas:todas};for(var k in todas)r[k]=todas[k];return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
