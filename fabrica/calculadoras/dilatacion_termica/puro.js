/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/dilatacion_termica.py. */
function numDt(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=max?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['lineal','superficial','volumetrica'].indexOf(modo)<0)return {error:'modo'};
  var x0=numDt(e.x0,1e9);if(isNaN(x0)||x0<=0)return {error:'x0'};
  var coef=numDt(e.coef,1e5);if(isNaN(coef))return {error:'coef'};
  var dt=numDt(e.dt,1e5);if(isNaN(dt))return {error:'dt'};
  var k=coef*(modo==='superficial'?2:1),delta=k*1e-6*x0*dt,fin=x0+delta;
  if(fin<=0)return {error:'rango'};
  var esc={lineal:1e3,superficial:1e4,volumetrica:1e3}[modo];
  return {resultado:delta*esc,variacion:delta,final:fin,coef_usado:k,relativa:delta/x0*100};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
