/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/equivalencia_masa_energia.py. */
var C_LUZ=299792458,E_EL=1.602176634e-19,U_KG=1.66053906892e-27,U_MASA={kg:1,g:1e-3,u:U_KG},U_ENE={J:1,kWh:3.6e6,MeV:E_EL*1e6};
function numEm(x,fac,tope){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x)*fac;return isFinite(n)&&n>0&&n<=tope?n:NaN;
}
function detalle(e){
  var mo=e.modo;if(mo!=='E'&&mo!=='m'&&mo!=='d')return {error:'modo'};
  var um=e.um===undefined?'kg':e.um,uE=e.uE===undefined?'J':e.uE,kg,j,a,b;
  if(mo!=='m'&&!U_MASA.hasOwnProperty(um))return {error:'um'};
  if(mo==='m'&&!U_ENE.hasOwnProperty(uE))return {error:'uE'};
  if(mo==='E'){
    kg=numEm(e.m,U_MASA[um],1e30);if(isNaN(kg))return {error:'m'};
    j=kg*C_LUZ*C_LUZ;
  }else if(mo==='m'){
    j=numEm(e.E,U_ENE[uE],1e47);if(isNaN(j))return {error:'E'};
    kg=j/C_LUZ/C_LUZ;
  }else{
    a=numEm(e.m1,1,1e40);if(isNaN(a))return {error:'m1'};
    b=numEm(e.m2,1,1e40);if(isNaN(b)||b>=a)return {error:'m2'};
    kg=(a-b)*U_MASA[um];if(kg>1e30)return {error:'m1'};
    j=kg*C_LUZ*C_LUZ;
  }
  var ev=j/E_EL,d={j:j,kwh:j/3.6e6,ev:ev,mev:ev/1e6,kg:kg,u:kg/U_KG};
  d.resultado=mo==='E'?d.j:(mo==='m'?d.kg:d.mev);
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
