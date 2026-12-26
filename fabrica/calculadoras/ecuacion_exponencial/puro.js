/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_exponencial.py. */
function numEx(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e9)?v:NaN;
}
function detalle(e){
  var base=e.base===undefined?'num':e.base,a,b,c,d,k,lnb,x=null,lq=null,u=null,tipo,n;
  if(base!=='num'&&base!=='e')return {error:'base'};
  a=numEx(e.a);if(isNaN(a)||Math.abs(a)<1e-9)return {error:'a'};
  if(base==='e'){b=Math.E;lnb=1;}
  else{b=numEx(e.b);if(isNaN(b)||b<1e-6||b>1e6||Math.abs(b-1)<1e-6)return {error:'b'};lnb=Math.log(b);}
  k=numEx(e.k);if(isNaN(k)||Math.abs(k)<1e-6||Math.abs(k)>1e6)return {error:'k'};
  c=numEx(e.c);if(isNaN(c))return {error:'c'};
  d=numEx(e.d);if(isNaN(d))return {error:'d'};
  var dif=d-c;if(Math.abs(dif)<=1e-12*(Math.abs(c)+Math.abs(d)))dif=0;
  var q=dif/a+0;
  if(q>0){tipo='unica';n=1;lq=Math.log(q)+0;u=lq/lnb+0;x=u/k+0;}
  else{tipo='sin_solucion';n=0;}
  return {resultado:q,q:q,tipo:tipo,n_sol:n,base_b:b,ln_q:lq,ln_b:lnb,u:u,x:x};
}
function calcular(e){var r=detalle(e);return r.error?null:r.resultado;}
