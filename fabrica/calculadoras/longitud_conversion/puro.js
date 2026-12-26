/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/longitud_conversion.py */
var FAMILIAS={"longitud": ["mm", "cm", "m", "km", "in", "ft", "yd", "mi", "nmi"]};
var FACTOR={mm:0.001,cm:0.01,m:1,km:1000,in:0.0254,ft:0.3048,yd:0.9144,mi:1609.344,nmi:1852};
var DEFECTOS={"longitud": ["mi", "km"]};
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
