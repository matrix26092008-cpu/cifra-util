/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_primer_grado.py. */
function numEc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e9)?v:NaN;
}
function restaEc(p,q){var d=p-q;return Math.abs(d)<=1e-12*(Math.abs(p)+Math.abs(q))?0:d;}
function detalle(e){
  var v={},l=['a','b','c','d'],i,x=null,m=null,tipo,n;
  for(i=0;i<4;i++){v[l[i]]=numEc(e[l[i]]);if(isNaN(v[l[i]]))return {error:l[i]};}
  var A=restaEc(v.a,v.c)+0,B=restaEc(v.d,v.b)+0;
  if(A!==0){tipo='unica';n=1;x=B/A+0;m=v.a*x+v.b+0;}
  else if(B===0){tipo='infinitas';n=-1;}
  else{tipo='sin_solucion';n=0;}
  return {resultado:A,coef:A,termino:B,tipo:tipo,n_sol:n,x:x,miembro:m};
}
function calcular(e){var r=detalle(e);return r.error?null:r.resultado;}
