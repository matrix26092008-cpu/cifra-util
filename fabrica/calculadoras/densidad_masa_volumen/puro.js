/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/densidad_masa_volumen.py. */
var U_MASA={g:0.001,kg:1,t:1000},U_VOL={cm3:1e-6,ml:1e-6,l:0.001,m3:1},U_DENS={g_cm3:1000,kg_m3:1,kg_l:1000};
function numDen(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e12?n:NaN;
}
function detalle(e){
  var mo=e.modo;if(['d','m','v'].indexOf(mo)<0)return {error:'modo'};
  var um=e.um===undefined?'g':e.um,uv=e.uv===undefined?'cm3':e.uv,ud=e.ud===undefined?'g_cm3':e.ud;
  if(!U_MASA.hasOwnProperty(um))return {error:'um'};
  if(!U_VOL.hasOwnProperty(uv))return {error:'uv'};
  if(!U_DENS.hasOwnProperty(ud))return {error:'ud'};
  var M=numDen(e.m),V=numDen(e.v),D=numDen(e.d);
  if(mo==='d'){
    if(isNaN(M))return {error:'m'};if(isNaN(V))return {error:'v'};
    D=M*U_MASA[um]/(V*U_VOL[uv])/U_DENS[ud];
  }else if(mo==='m'){
    if(isNaN(D))return {error:'d'};if(isNaN(V))return {error:'v'};
    M=D*U_DENS[ud]*V*U_VOL[uv]/U_MASA[um];
  }else{
    if(isNaN(M))return {error:'m'};if(isNaN(D))return {error:'d'};
    V=M*U_MASA[um]/(D*U_DENS[ud])/U_VOL[uv];
  }
  var si=D*U_DENS[ud],s={m:M,v:V,d:D,kg_m3:si,g_cm3:si/1000};
  s.resultado=s[mo];
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
