/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/moles_masa_molar.py. */
var U_MASA={mg:0.001,g:1,kg:1000},AVOGADRO=6.02214076e23;
function numPos(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e12?v:NaN;
}
function detalle(e){
  var mo=e.modo;if(['n','m','M'].indexOf(mo)<0)return {error:'modo'};
  var um=e.um===undefined?'g':e.um;if(!U_MASA.hasOwnProperty(um))return {error:'um'};
  var n=numPos(e.n),m=numPos(e.m),M=numPos(e.M);
  if(mo==='n'){
    if(isNaN(m))return {error:'m'};if(isNaN(M))return {error:'M'};
    n=m*U_MASA[um]/M;
  }else if(mo==='m'){
    if(isNaN(n))return {error:'n'};if(isNaN(M))return {error:'M'};
    m=n*M/U_MASA[um];
  }else{
    if(isNaN(m))return {error:'m'};if(isNaN(n))return {error:'n'};
    M=m*U_MASA[um]/n;
  }
  var s={n:n,m:m,M:M,N:n*AVOGADRO,N_e23:n*AVOGADRO/1e23};
  s.resultado=s[mo];
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
