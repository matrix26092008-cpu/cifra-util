/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ley_gases_ideales.py. */
var R_GAS=8.314462618,N_AVOGADRO=6.02214076e23;
function numGas(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e9?n:NaN;
}
function detalle(e){
  var m=e.modo,o=['p','v','n','t'];if(o.indexOf(m)<0)return {error:'modo'};
  var x={},j,k;
  for(j=0;j<4;j++){k=o[j];if(k===m)continue;x[k]=numGas(e[k]);if(isNaN(x[k]))return {error:k};}
  if(m==='p')x.p=x.n*R_GAS*x.t/x.v;
  else if(m==='v')x.v=x.n*R_GAS*x.t/x.p;
  else if(m==='n')x.n=x.p*x.v/(R_GAS*x.t);
  else x.t=x.p*x.v/(x.n*R_GAS);
  x.tc=x.t-273.15;x.moleculas=x.n*N_AVOGADRO;x.resultado=x[m];
  return x;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
