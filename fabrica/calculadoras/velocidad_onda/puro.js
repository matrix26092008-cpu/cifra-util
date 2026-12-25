/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/velocidad_onda.py. */
var U_VEL={m_s:1,km_s:1000},U_LON={m:1,cm:0.01,mm:0.001,nm:1e-9},U_FRE={hz:1,khz:1000,mhz:1e6};
function numOnda(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e12?n:NaN;
}
function detalle(e){
  var mo=e.modo;if(['v','l','f'].indexOf(mo)<0)return {error:'modo'};
  var uv=e.uv===undefined?'m_s':e.uv,ul=e.ul===undefined?'m':e.ul,uf=e.uf===undefined?'hz':e.uf;
  if(!U_VEL.hasOwnProperty(uv))return {error:'uv'};
  if(!U_LON.hasOwnProperty(ul))return {error:'ul'};
  if(!U_FRE.hasOwnProperty(uf))return {error:'uf'};
  var V=numOnda(e.v),L=numOnda(e.l),F=numOnda(e.f);
  if(mo==='v'){
    if(isNaN(L))return {error:'l'};if(isNaN(F))return {error:'f'};
    V=L*U_LON[ul]*F*U_FRE[uf]/U_VEL[uv];
  }else if(mo==='l'){
    if(isNaN(V))return {error:'v'};if(isNaN(F))return {error:'f'};
    L=V*U_VEL[uv]/(F*U_FRE[uf])/U_LON[ul];
  }else{
    if(isNaN(V))return {error:'v'};if(isNaN(L))return {error:'l'};
    F=V*U_VEL[uv]/(L*U_LON[ul])/U_FRE[uf];
  }
  var s={v:V,l:L,f:F,t:1/(F*U_FRE[uf])};
  s.resultado=s[mo];
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
