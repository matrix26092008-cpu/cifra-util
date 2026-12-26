/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ley_velocidad_reaccion.py. */
function numVel(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=1e-12&&v<=1e12?v:NaN;
}
function ordenVel(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return v===0||v===1||v===2||v===3?v:NaN;
}
function detalle(e){
  var mo=e.modo;if(['v','k','orden'].indexOf(mo)<0)return {error:'modo'};
  var x={},i,q;
  if(mo==='orden'){
    q=['a1','v1','a2','v2'];
    for(i=0;i<4;i++){x[q[i]]=numVel(e[q[i]]);if(isNaN(x[q[i]]))return {error:q[i]};}
    if(Math.abs(x.a2/x.a1-1)<1e-9)return {error:'a2'};
    var o=Math.log(x.v2/x.v1)/Math.log(x.a2/x.a1);
    return {orden:o,rc:x.a2/x.a1,rv:x.v2/x.v1,resultado:o};
  }
  var m=ordenVel(e.m===undefined?1:e.m),n=ordenVel(e.n===undefined?0:e.n);
  if(isNaN(m))return {error:'m'};
  if(isNaN(n))return {error:'n'};
  var a=numVel(e.a);if(isNaN(a))return {error:'a'};
  var b=n?numVel(e.b):1;if(isNaN(b))return {error:'b'};
  var p=Math.pow(a,m)*Math.pow(b,n),k,vel;
  if(mo==='v'){k=numVel(e.k);if(isNaN(k))return {error:'k'};vel=k*p;}
  else{vel=numVel(e.vel);if(isNaN(vel))return {error:'vel'};k=vel/p;}
  return {vel:vel,k:k,total:m+n,resultado:mo==='v'?vel:k};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
