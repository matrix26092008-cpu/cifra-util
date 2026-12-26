/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/temperatura_equilibrio_mezcla.py. */
function numMz(x,k){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);
  if(!isFinite(n)||n>1e6||(k!=='t'&&n<=0)||(k==='t'&&n<-273.15))return NaN;
  return n;
}
function detalle(e){
  var ids=['m1','c1','t1','m2','c2','t2'],x={},i,k;
  for(i=0;i<6;i++){k=ids[i];x[k]=numMz(e[k],k.charAt(0));if(isNaN(x[k]))return {error:k};}
  var k1=x.m1*x.c1,k2=x.m2*x.c2;
  if(!(k1+k2>0))return {error:'rango'};
  var tf=(k1*x.t1+k2*x.t2)/(k1+k2)+0,q=k1*(x.t1-tf)+0;
  return {resultado:tf,capacidad1:k1,capacidad2:k2,calor:q,kj:q/1000,dt1:tf-x.t1+0,dt2:tf-x.t2+0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
