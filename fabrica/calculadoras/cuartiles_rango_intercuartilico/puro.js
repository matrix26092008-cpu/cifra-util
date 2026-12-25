/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/cuartiles_rango_intercuartilico.py
   (métodos: mitades = medianas de las mitades; nmas1 = posición p·(n+1) interpolada; cdf = n·p redondeado arriba o media si es entero). */
function medianaCq(v){var n=v.length;return n%2?v[(n-1)/2]:(v[n/2-1]+v[n/2])/2;}
function cuartilCq(v,p,metodo){
  var n=v.length,h,k;
  if(metodo==='mitades')return medianaCq(p<0.5?v.slice(0,Math.floor(n/2)):v.slice(Math.floor((n+1)/2)));
  if(metodo==='nmas1'){
    h=p*(n+1);k=Math.floor(h);
    if(k<1)return v[0];
    if(k>=n)return v[n-1];
    return v[k-1]+(h-k)*(v[k]-v[k-1]);
  }
  h=p*n;
  if(h===Math.floor(h))return (v[h-1]+v[h])/2;
  return v[Math.ceil(h)-1];
}
function detalle(e){
  var metodo=e.metodo===undefined?'cdf':e.metodo;
  if(metodo!=='mitades'&&metodo!=='nmas1'&&metodo!=='cdf')return {error:'metodo'};
  var D=e.datos,i,x;
  if(!Array.isArray(D)||D.length<4||D.length>500)return {error:'datos'};
  for(i=0;i<D.length;i++){x=D[i];if(typeof x!=='number'||!isFinite(x)||Math.abs(x)>1e9)return {error:'datos'};}
  var v=D.slice().sort(function(a,b){return a-b;}),q1=cuartilCq(v,0.25,metodo),q3=cuartilCq(v,0.75,metodo);
  return {resultado:q3-q1,ric:q3-q1,q1:q1,mediana:medianaCq(v),q3:q3,n:v.length,minimo:v[0],maximo:v[v.length-1]};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
