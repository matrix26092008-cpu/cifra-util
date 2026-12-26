/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/temperatura_conversion.py */
var ORDEN=["C","F","K","R"];
var LIMITE=1e12;
function aKelvin(v,u){return u==='K'?v:u==='C'?v+273.15:u==='F'?(v+459.67)/1.8:v/1.8;}
function desdeKelvin(k,u){return u==='K'?k:u==='C'?k-273.15:u==='F'?k*1.8-459.67:k*1.8;}
function detalle(e){
  if(ORDEN.indexOf(e.de)<0)return {error:'de'};
  if(ORDEN.indexOf(e.a)<0)return {error:'a'};
  var v=e.valor===''||e.valor===null||e.valor===undefined||typeof e.valor==='boolean'?NaN:Number(e.valor);
  if(!(Math.abs(v)<=LIMITE))return {error:'valor'};
  var k=aKelvin(v,e.de);
  if(k<-1e-9)return {error:'valor'};
  k=Math.max(0,k);
  var todas={};
  ORDEN.forEach(function(u){var x=desdeKelvin(k,u);todas[u]=Math.abs(x)<1e-9?0:x;});
  todas[e.de]=v;
  var r={resultado:todas[e.a],todas:todas};for(var k in todas)r[k]=todas[k];return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
