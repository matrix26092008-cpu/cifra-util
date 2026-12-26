/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/esperanza_matematica.py:
   E(X) = Σ x·p; Var(X) = Σ (x − E(X))²·p; desviación típica = raíz de la varianza. */
function suma(v){var s=0,c=0,i,t,x;for(i=0;i<v.length;i++){x=v[i];t=s+x;if(Math.abs(s)>=Math.abs(x))c+=(s-t)+x;else c+=(x-t)+s;s=t;}return s+c;}
function lista(a,max){
  if(!Array.isArray(a)||a.length<1||a.length>100)return null;
  for(var i=0;i<a.length;i++)if(typeof a[i]!=='number'||!isFinite(a[i])||Math.abs(a[i])>max)return null;
  return a;
}
function detalle(e){
  var x=lista(e.valores,1e9);if(!x)return {error:'valores'};
  var p=lista(e.probabilidades,1);if(!p||Math.min.apply(null,p)<0)return {error:'probabilidades'};
  if(x.length!==p.length)return {error:'longitud'};
  var total=suma(p);
  if(Math.abs(total-1)>1e-6)return {error:'suma',suma:total};
  var i,xp=[],q=[];
  for(i=0;i<x.length;i++)xp.push(x[i]*p[i]);
  var mu=suma(xp);
  for(i=0;i<x.length;i++)q.push((x[i]-mu)*(x[i]-mu)*p[i]);
  var v=suma(q),x2=suma(x.map(function(a,j){return a*a*p[j];}));
  return {resultado:mu,esperanza:mu,varianza:v,desviacion:Math.sqrt(v),esperanza_cuadrado:x2,suma_probabilidades:total,n:x.length,productos:xp,terminos_varianza:q};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
