/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/concentracion_disolucion.py. */
var U_VOL={ml:0.001,l:1};
function numPos(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e12?v:NaN;
}
function detalle(e){
  var mo=e.modo;if(['c','m','dc','dv'].indexOf(mo)<0)return {error:'modo'};
  var uv=e.uv===undefined?'ml':e.uv;if(!U_VOL.hasOwnProperty(uv))return {error:'uv'};
  var pide={c:['m','M','v'],m:['c','M','v'],dc:['c1','v1','v2'],dv:['c1','c2','v2']}[mo],x={},i;
  for(i=0;i<pide.length;i++){x[pide[i]]=numPos(e[pide[i]]);if(isNaN(x[pide[i]]))return {error:pide[i]};}
  var s,n;
  if(mo==='c'){
    var l=x.v*U_VOL[uv];n=x.m/x.M;
    s={mol_L:n/l,g_L:x.m/l,n:n,m:x.m};s.resultado=s.mol_L;
  }else if(mo==='m'){
    n=x.c*x.v*U_VOL[uv];
    s={mol_L:x.c,g_L:x.c*x.M,n:n,m:n*x.M};s.resultado=s.m;
  }else if(mo==='dc'){
    if(x.v2<x.v1)return {error:'v2'};
    s={c2:x.c1*x.v1/x.v2,v1:x.v1,n:x.c1*x.v1*U_VOL[uv],factor:x.v2/x.v1};s.resultado=s.c2;
  }else{
    if(x.c2>x.c1)return {error:'c2'};
    s={c2:x.c2,v1:x.c2*x.v2/x.c1,n:x.c2*x.v2*U_VOL[uv],factor:x.c1/x.c2};s.resultado=s.v1;
  }
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
