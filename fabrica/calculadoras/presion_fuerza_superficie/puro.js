/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/presion_fuerza_superficie.py. */
function numPr(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=max?n:NaN;
}
function detalle(e){
  var p;
  if(e.modo==='sup'){
    var uni=e.uni===undefined?'m2':e.uni;if(uni!=='m2'&&uni!=='cm2')return {error:'uni'};
    var f=numPr(e.f,1e12);if(isNaN(f))return {error:'f'};
    var s=numPr(e.s,1e12);if(isNaN(s))return {error:'s'};
    p=f/(uni==='cm2'?s/10000:s);
  }else if(e.modo==='hid'){
    var r=numPr(e.rho,1e5);if(isNaN(r))return {error:'rho'};
    var h=numPr(e.h,1e5);if(isNaN(h))return {error:'h'};
    var g=numPr(e.g,100);if(isNaN(g))return {error:'g'};
    p=r*g*h;
  }else return {error:'modo'};
  return {p:p,kpa:p/1000,bar:p/100000};
}
function calcular(e){var d=detalle(e);return d.error?null:d.p;}
