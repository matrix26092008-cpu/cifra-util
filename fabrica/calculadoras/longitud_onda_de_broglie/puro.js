/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/longitud_onda_de_broglie.py. */
var H_PL=6.62607015e-34,E_EL=1.602176634e-19,C_LUZ=299792458;
var MASA={e:9.1093837139e-31,p:1.67262192595e-27,n:1.67492750056e-27},U_ENE={ev:E_EL,j:1};
function numDb(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);if(!isFinite(v)||!(v>0)||v>1e30)return NaN;return v;
}
function detalle(e){
  var part=e.part===undefined?'e':e.part,mo=e.modo===undefined?'v':e.modo,masa,v;
  if(mo!=='v'&&mo!=='k')return {error:'modo'};
  if(part==='o'){masa=numDb(e.m);if(!(masa>=1e-40))return {error:'m'};}
  else if(MASA.hasOwnProperty(part))masa=MASA[part];
  else return {error:'part'};
  if(mo==='v'){v=numDb(e.vel);if(!(v<C_LUZ&&v>=1e-20))return {error:'vel'};}
  else{var ue=e.ue===undefined?'ev':e.ue;if(!U_ENE.hasOwnProperty(ue))return {error:'ue'};
    var k=numDb(e.ek)*U_ENE[ue];if(isNaN(k)||!(k>0))return {error:'ek'};
    v=Math.sqrt(2*k/masa);if(!(v<C_LUZ&&v>=1e-20))return {error:'ek'};}
  var p=masa*v,l=H_PL/p;
  return {l_m:l,l_nm:l*1e9,l_pm:l*1e12,p:p,v:v,m:masa,ek_ev:0.5*masa*v*v/E_EL,beta:v/C_LUZ,aviso_rel:v/C_LUZ>0.1,resultado:l*1e12};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
