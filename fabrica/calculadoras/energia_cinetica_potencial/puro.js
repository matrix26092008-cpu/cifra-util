/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/energia_cinetica_potencial.py. */
function numEn(x,max,cero){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=0&&v<=max&&(cero||v>0)?v:NaN;
}
function detalle(e){
  var m=numEn(e.m,1e9,false);if(isNaN(m))return {error:'m'};
  var v=numEn(e.v,1e6,true);if(isNaN(v))return {error:'v'};
  var h=numEn(e.h,1e6,true);if(isNaN(h))return {error:'h'};
  var g=numEn(e.g,1000,false);if(isNaN(g))return {error:'g'};
  var ec=0.5*m*v*v,ep=m*g*h;
  return {resultado:ec,cinetica:ec,potencial:ep,suma:ec+ep};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
