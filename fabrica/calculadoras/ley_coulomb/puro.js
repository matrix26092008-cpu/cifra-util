/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ley_coulomb.py. */
var EPS0=8.8541878188e-12;
var UQ_COU={c:1,mc:1e-3,uc:1e-6,nc:1e-9},UR_COU={m:1,cm:1e-2,mm:1e-3};
function numCou(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&Math.abs(n)<=1e9?n:NaN;
}
function detalle(e){
  var u1=e.uq1===undefined?'uc':e.uq1,u2=e.uq2===undefined?'uc':e.uq2,ur=e.ur===undefined?'m':e.ur;
  if(!UQ_COU.hasOwnProperty(u1))return {error:'q1'};
  if(!UQ_COU.hasOwnProperty(u2))return {error:'q2'};
  if(!UR_COU.hasOwnProperty(ur))return {error:'r'};
  var a=numCou(e.q1),b=numCou(e.q2),d=numCou(e.r);
  if(isNaN(a))return {error:'q1'};
  if(isNaN(b))return {error:'q2'};
  if(isNaN(d))return {error:'r'};
  a*=UQ_COU[u1];b*=UQ_COU[u2];d*=UR_COU[ur];
  if(!(d>=1e-15))return {error:'r'};
  var k=1/(4*Math.PI*EPS0),f=k*Math.abs(a*b)/(d*d);
  var signo=(a===0||b===0)?0:((a>0)===(b>0)?1:-1);
  return {resultado:f,signo:signo,k:k,q1_c:a,q2_c:b,r_m:d};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
