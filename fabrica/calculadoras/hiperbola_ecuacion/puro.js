/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/hiperbola_ecuacion.py. */
function numHI(v){
  if(v===undefined||v===null||v===''||typeof v==='boolean')return null;
  var x=Number(v);
  if(!isFinite(x)||(x!==0&&!(Math.abs(x)>=1e-6&&Math.abs(x)<=1e6)))return null;
  return x+0;
}
function detalle(e){
  var ks=['h','k','a','b'],d={},i;
  for(i=0;i<ks.length;i++){d[ks[i]]=numHI(e[ks[i]]);if(d[ks[i]]===null)return {error:ks[i]};}
  var h=d.h,k=d.k,a=d.a,b=d.b,eje=e.eje===undefined?'x':e.eje;
  if(a<=0)return {error:'a'};
  if(b<=0)return {error:'b'};
  if(eje!=='x'&&eje!=='y')return {error:'eje'};
  var c=Math.hypot(a,b),hor=eje==='x',m=hor?b/a:a/b;
  return {excentricidad:c/a,a:a,b:b,c:c,
    v1x:hor?h-a:h,v1y:hor?k:k-a,v2x:hor?h+a:h,v2y:hor?k:k+a,
    f1x:hor?h-c:h,f1y:hor?k:k-c,f2x:hor?h+c:h,f2y:hor?k:k+c,
    pendiente:m,n1:k-m*h+0,n2:k+m*h+0,diferencia:2*a};
}
function calcular(e){var d=detalle(e);return d.error?null:d.excentricidad;}
