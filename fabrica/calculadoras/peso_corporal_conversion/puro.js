/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/peso_corporal_conversion.py */
function vacioCv(x){return x===''||x===null||x===undefined;}
var FACTOR={kg:1,lb:0.45359237,st:14*0.45359237};
var ORDEN=["kg", "lb", "st"];
var LIMITE=1e6;
function numero(x){return vacioCv(x)||typeof x==='boolean'?NaN:Number(x);}
function detalle(e){
  if(typeof e.de!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.de))return {error:'de'};
  if(typeof e.a!=='string'||!Object.prototype.hasOwnProperty.call(FACTOR,e.a))return {error:'a'};
  var v=numero(e.valor);
  if(!isFinite(v)||v<0||v>LIMITE)return {error:'valor'};
  var extra=0;
  if(e.de==='st'){
    extra=vacioCv(e.libras)?0:numero(e.libras);
    if(!isFinite(extra)||extra<0||extra>LIMITE)return {error:'libras'};
  }
  var base=v*FACTOR[e.de]+extra*FACTOR.lb,todas={};
  ORDEN.forEach(function(u){todas[u]=base/FACTOR[u];});
  var ent=Math.floor(todas.st+1e-9);
  todas.st_enteras=ent;
  todas.st_libras=Math.max(0,todas.lb-14*ent);
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
