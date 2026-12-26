/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/binomio_newton.py. */
function numBin(v){
  if(v===undefined||v===null||v===''||typeof v==='boolean')return null;
  var x=Number(v);return isFinite(x)?x:null;
}
function baseBin(v){var x=numBin(v);if(x===null||(x!==0&&!(Math.abs(x)>=0.001&&Math.abs(x)<=20)))return null;return x+0;}
function enteroBin(v,max){var x=numBin(v);if(x===null||x!==Math.floor(x)||x<0||x>max)return null;return x+0;}
function potBin(x,n){var r=1;for(var i=0;i<n;i++)r*=x;return r;}
function filaBin(n){var f=[1];for(var m=0;m<n;m++){var s=[1];for(var i=1;i<f.length;i++)s.push(f[i-1]+f[i]);s.push(1);f=s;}return f;}
function detalle(e){
  var a=baseBin(e.a);if(a===null)return {error:'a'};
  var b=baseBin(e.b);if(b===null)return {error:'b'};
  var n=enteroBin(e.n,10);if(n===null)return {error:'n'};
  var k=enteroBin(e.k,n);if(k===null)return {error:'k'};
  var fila=filaBin(n),c=[],suma=0,i;
  for(i=0;i<=n;i++){c.push(fila[i]*potBin(a,i)*potBin(b,n-i)+0);suma+=c[i];}
  var sal={coeficiente:c[k],binomial:fila[k],suma:suma+0,terminos:n+1,fila:fila,coeficientes:c.slice().reverse()};
  for(i=0;i<11;i++)sal['c'+i]=i<=n?c[i]:0;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.coeficiente;}
