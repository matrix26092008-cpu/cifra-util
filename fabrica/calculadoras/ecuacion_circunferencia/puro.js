/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_circunferencia.py. */
function numCi(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=max)?v:NaN;
}
function detalle(e){
  var modo=e.modo===undefined?'centro':e.modo,h,k,r,r2,D,E,F;
  if(modo==='centro'){
    h=numCi(e.h,1e6);if(isNaN(h))return {error:'h'};
    k=numCi(e.k,1e6);if(isNaN(k))return {error:'k'};
    r=numCi(e.r,1e6);if(isNaN(r)||r<=0)return {error:'r'};
    r2=r*r;D=-2*h+0;E=-2*k+0;F=h*h+k*k-r2+0;
  }else if(modo==='general'){
    D=numCi(e.D,2e6);if(isNaN(D))return {error:'D'};
    E=numCi(e.E,2e6);if(isNaN(E))return {error:'E'};
    F=numCi(e.F,3e12);if(isNaN(F))return {error:'F'};
    h=-D/2+0;k=-E/2+0;r2=h*h+k*k-F;
    if(Math.abs(r2)<=1e-12*Math.max(1,h*h+k*k,Math.abs(F)))return {error:'punto'};
    if(r2<0)return {error:'vacia'};
    r=Math.sqrt(r2);
  }else return {error:'modo'};
  return {resultado:r,h:h,k:k,r:r,r2:r2,D:D,E:E,F:F};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
