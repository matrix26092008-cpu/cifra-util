/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/energia_foton.py. */
var H_PL=6.62607015e-34,C_LUZ=299792458,E_EL=1.602176634e-19,U_FRE={thz:1e12,hz:1},U_LON={nm:1e-9,m:1};
function numFot(x,fac,tope){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x)*fac;return isFinite(n)&&n>0&&n<=tope?n:NaN;
}
function detalle(e){
  var mo=e.modo;if(mo!=='f'&&mo!=='l')return {error:'modo'};
  var uf=e.uf===undefined?'thz':e.uf,ul=e.ul===undefined?'nm':e.ul,F,L;
  if(!U_FRE.hasOwnProperty(uf))return {error:'uf'};
  if(!U_LON.hasOwnProperty(ul))return {error:'ul'};
  if(mo==='f'){F=numFot(e.f,U_FRE[uf],1e30);if(isNaN(F))return {error:'f'};L=C_LUZ/F;}
  else{L=numFot(e.l,U_LON[ul],1e12);if(isNaN(L))return {error:'l'};F=C_LUZ/L;}
  var j=H_PL*F,ev=j/E_EL;
  return {ev:ev,j:j,f_thz:F/1e12,l_nm:L/1e-9,resultado:ev};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
