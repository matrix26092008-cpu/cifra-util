/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/angulos_poligono_triangulo.py. */
function numAn(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function detalle(e){
  var n=numAn(e.lados),EPS=1e-9,A=e.angulos,c=0,i,a;
  if(isNaN(n)||n!==Math.floor(n)||n<3||n>12)return {error:'lados'};
  if(!Array.isArray(A)||A.length!==n-1)return {error:'cuantos'};
  for(i=0;i<A.length;i++){a=numAn(A[i]);if(isNaN(a)||!(a>EPS&&a<360-EPS)||Math.abs(a-180)<EPS)return {error:'angulos'};c+=a;}
  var suma=(n-2)*180,x=suma-c;
  if(!(x>EPS&&x<360-EPS)||Math.abs(x-180)<EPS)return {error:'suma'};
  return {resultado:x,angulo_falta:x,suma:suma,suma_conocidos:c,triangulos:n-2,exterior:x<180?180-x:null};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
