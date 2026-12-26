/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/resistividad_conductor.py. */
var URHO_RC={mm2:1,m:1e6};
function numRc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e12?n:NaN;
}
function detalle(e){
  var m=e.modo;if(['r','rho','l','s'].indexOf(m)<0)return {error:'modo'};
  var u=e.urho===undefined?'mm2':e.urho;
  if(!URHO_RC.hasOwnProperty(u))return {error:'urho'};
  var falta=null,R,p,L,S;
  function leer(k){var x=numRc(e[k]);if(isNaN(x)&&!falta)falta=k;return x;}
  if(m==='r'){p=leer('rho')*URHO_RC[u];L=leer('l');S=leer('s');R=p*L/S;}
  else if(m==='rho'){R=leer('r');L=leer('l');S=leer('s');p=R*S/L;}
  else if(m==='l'){R=leer('r');p=leer('rho')*URHO_RC[u];S=leer('s');L=R*S/p;}
  else{R=leer('r');p=leer('rho')*URHO_RC[u];L=leer('l');S=p*L/R;}
  if(falta)return {error:falta};
  var res={r_ohm:R,rho_mm2:p,rho_m:p/1e6,l_m:L,s_mm2:S};
  res.resultado=res[{r:'r_ohm',rho:'rho_mm2',l:'l_m',s:'s_mm2'}[m]];
  return res;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
