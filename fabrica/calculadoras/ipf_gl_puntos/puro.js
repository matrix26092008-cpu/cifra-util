/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ipf_gl_puntos.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var COEF={
  'hombre|equipado|completa':[1236.25115,1449.21864,0.01644],
  'hombre|clasico|completa':[1199.72839,1025.18162,0.00921],
  'hombre|equipado|banca':[381.22073,733.79378,0.02398],
  'hombre|clasico|banca':[320.98041,281.40258,0.01008],
  'mujer|equipado|completa':[758.63878,949.31382,0.02435],
  'mujer|clasico|completa':[610.32796,1045.59282,0.03048],
  'mujer|equipado|banca':[221.82209,357.00377,0.02937],
  'mujer|clasico|banca':[142.40398,442.52671,0.04724]};
function coefSinRedondear(k,w){var p=COEF[k],d=p[0]-p[1]*Math.exp(-p[2]*w);return d>0?100/d:NaN;}
function detalle(e){
  var k=e.sexo+'|'+e.equipo+'|'+e.prueba,t=num(e.total),w=num(e.peso_corporal);
  if(!COEF[k])return {error:'modalidad'};
  if(!(t>0&&t<=1500))return {error:'total'};
  if(!(w>=40&&w<=200))return {error:'peso_corporal'};
  var c=coefSinRedondear(k,w);if(!(c>0))return {error:'peso_corporal'};
  c=Math.round(c*1e6)/1e6;
  return {coeficiente:c,puntos:Math.round(c*t*1e6)/1e6,total_para_100:100/c};
}
function calcular(e){var d=detalle(e);return d.error?null:d.puntos;}
