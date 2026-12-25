/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/efecto_fotoelectrico.py. */
var H_PL=6.62607015e-34,C_LUZ=299792458,E_EL=1.602176634e-19;
var U_FRE={thz:1e12,hz:1},U_LON={nm:1e-9,m:1},U_TRA={ev:1,j:1/E_EL};
function numFe(x,fac,tope,cero){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x)*fac;if(!isFinite(v)||v<0||v>tope||(v===0&&!cero))return NaN;return v;
}
function detalle(e){
  var mo=e.modo;if(mo!=='f'&&mo!=='l')return {error:'modo'};
  var met=e.met===undefined?'w':e.met;if(met!=='w'&&met!=='f0'&&met!=='v')return {error:'met'};
  var F,L,W;
  if(mo==='f'){var uf=e.uf===undefined?'thz':e.uf;if(!U_FRE.hasOwnProperty(uf))return {error:'uf'};
    F=numFe(e.f,U_FRE[uf],1e30);if(isNaN(F))return {error:'f'};L=C_LUZ/F;}
  else{var ul=e.ul===undefined?'nm':e.ul;if(!U_LON.hasOwnProperty(ul))return {error:'ul'};
    L=numFe(e.l,U_LON[ul],1e12);if(isNaN(L))return {error:'l'};F=C_LUZ/L;}
  var ev=H_PL*F/E_EL;
  if(met==='w'){var uw=e.uw===undefined?'ev':e.uw;if(!U_TRA.hasOwnProperty(uw))return {error:'uw'};
    W=numFe(e.w,U_TRA[uw],1e12);if(isNaN(W))return {error:'w'};}
  else if(met==='f0'){var f0=numFe(e.f0,1e12,1e30);if(isNaN(f0))return {error:'f0'};W=H_PL*f0/E_EL;}
  else{var vs=numFe(e.vs,1,1e12,true);if(isNaN(vs))return {error:'vs'};W=ev-vs;if(!(W>0))return {error:'vs'};}
  var k=ev-W;if(Math.abs(k)<=1e-12*ev)k=0;
  var emite=k>=0;k=Math.max(k,0);
  var F0=W*E_EL/H_PL;
  return {ev:ev,w:W,k:k,kj:k*E_EL,v_frenado:k,f0_thz:F0/1e12,l0_nm:C_LUZ/F0/1e-9,f_thz:F/1e12,l_nm:L/1e-9,emite:emite,resultado:k};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
