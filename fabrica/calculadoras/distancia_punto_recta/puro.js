/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distancia_punto_recta.py. */
function numPR(v){
  if(v===undefined||v===null||v===''||typeof v==='boolean')return null;
  var x=Number(v);
  if(!isFinite(x)||(x!==0&&!(Math.abs(x)>=1e-6&&Math.abs(x)<=1e6)))return null;
  return x+0;
}
function detalle(e){
  var k=['a','b','c','x0','y0'],d={},i;
  for(i=0;i<k.length;i++){d[k[i]]=numPR(e[k[i]]);if(d[k[i]]===null)return {error:k[i]};}
  var a=d.a,b=d.b,c=d.c,x0=d.x0,y0=d.y0;
  if(a===0&&b===0)return {error:'recta'};
  var v=a*x0+b*y0+c;
  if(Math.abs(v)<=1e-12*(Math.abs(a*x0)+Math.abs(b*y0)+Math.abs(c)))v=0;
  var n2=a*a+b*b,n=Math.sqrt(n2),t=v/n2;
  return {distancia:Math.abs(v)/n,pie_x:x0-a*t+0,pie_y:y0-b*t+0,valor:v,norma:n};
}
function calcular(e){var d=detalle(e);return d.error?null:d.distancia;}
