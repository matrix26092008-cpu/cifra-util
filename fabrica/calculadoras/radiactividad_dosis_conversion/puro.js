/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/radiactividad_dosis_conversion.py */
function vacio(x){return x===''||x===null||x===undefined;}
function numero(x){return vacio(x)||typeof x==='boolean'?NaN:Number(x);}
var propio=function(o,k){return typeof k==='string'&&Object.prototype.hasOwnProperty.call(o,k);};
var MAGNITUDES={
  actividad:{Bq:1,kBq:1e3,MBq:1e6,GBq:1e9,Ci:3.7e10,mCi:3.7e7,uCi:3.7e4},
  absorbida:{Gy:1,mGy:1e-3,uGy:1e-6,rad:1e-2,mrad:1e-5},
  equivalente:{Sv:1,mSv:1e-3,uSv:1e-6,rem:1e-2,mrem:1e-5}
};
var LIMITE=1e18;
function detalle(e){
  if(!propio(MAGNITUDES,e.magnitud))return {error:'magnitud'};
  var f=MAGNITUDES[e.magnitud];
  if(!propio(f,e.de))return {error:'de'};
  if(!propio(f,e.a))return {error:'a'};
  var v=numero(e.valor);
  if(!isFinite(v)||v<0||v>LIMITE)return {error:'valor'};
  var base=v*f[e.de],todas={};
  Object.keys(f).forEach(function(u){todas[u]=base/f[u];});
  todas.resultado=todas[e.a];
  return todas;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
