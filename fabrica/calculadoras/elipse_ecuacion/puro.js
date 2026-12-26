/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/elipse_ecuacion.py. */
function numEL(v){
  if(v===undefined||v===null||v===''||typeof v==='boolean')return null;
  var x=Number(v);
  if(!isFinite(x)||(x!==0&&!(Math.abs(x)>=1e-6&&Math.abs(x)<=1e6)))return null;
  return x+0;
}
function detalle(e){
  var ks=['h','k','p','q'],d={},i;
  for(i=0;i<ks.length;i++){d[ks[i]]=numEL(e[ks[i]]);if(d[ks[i]]===null)return {error:ks[i]};}
  var h=d.h,k=d.k,p=d.p,q=d.q;
  if(p<=0)return {error:'p'};
  if(q<=0)return {error:'q'};
  var a=Math.max(p,q),b=Math.min(p,q),c=Math.sqrt((a-b)*(a+b)),hor=p>=q;
  return {excentricidad:c/a,a:a,b:b,c:c,f1x:hor?h-c:h,f1y:hor?k:k-c,f2x:hor?h+c:h,f2y:hor?k:k+c,suma:2*a};
}
function calcular(e){var d=detalle(e);return d.error?null:d.excentricidad;}
