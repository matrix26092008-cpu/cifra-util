/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/regresion_lineal_correlacion.py. */
function sumaRl(v){var s=0,c=0,i,t,x;for(i=0;i<v.length;i++){x=v[i];t=s+x;if(Math.abs(s)>=Math.abs(x))c+=(s-t)+x;else c+=(x-t)+s;s=t;}return s+c;}
function okRl(x){return typeof x==='number'&&isFinite(x)&&Math.abs(x)<=1e9;}
function detalle(e){
  var D=e.datos,i,x0=null;
  if(!Array.isArray(D)||D.length<2||D.length>500)return {error:'datos'};
  for(i=0;i<D.length;i++){if(!Array.isArray(D[i])||D[i].length!==2||!okRl(D[i][0])||!okRl(D[i][1]))return {error:'datos'};}
  if(e.x0!==undefined&&e.x0!==null&&e.x0!==''){x0=Number(e.x0);if(typeof e.x0==='boolean'||!okRl(x0))return {error:'x0'};}
  var xs=D.map(function(p){return p[0];}),ys=D.map(function(p){return p[1];}),n=D.length;
  if(Math.min.apply(null,xs)===Math.max.apply(null,xs))return {error:'x_constante'};
  var mx=sumaRl(xs)/n,my=sumaRl(ys)/n,syy=0,sxy=0;
  var sxx=sumaRl(xs.map(function(v){return (v-mx)*(v-mx);}));
  if(Math.min.apply(null,ys)===Math.max.apply(null,ys))my=ys[0];
  else{
    syy=sumaRl(ys.map(function(v){return (v-my)*(v-my);}));
    sxy=sumaRl(xs.map(function(v,k){return (v-mx)*(ys[k]-my);}));
  }
  if(sxx===0)return {error:'x_constante'};
  var b=sxy/sxx+0,a=my-b*mx+0,r=null;
  if(!isFinite(a)||!isFinite(b))return {error:'x_constante'};
  if(syy>0)r=Math.max(-1,Math.min(1,sxy/(Math.sqrt(sxx)*Math.sqrt(syy))))+0;
  return {resultado:b,pendiente:b,ordenada:a,r:r,r2:r===null?null:r*r,n:n,media_x:mx,media_y:my,prediccion:x0===null?null:a+b*x0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
