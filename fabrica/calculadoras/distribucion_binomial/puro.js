/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distribucion_binomial.py. */
function numBin(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function probBin(n,p){
  var l=[],j,c=0;
  if(p===0||p===1){for(j=0;j<=n;j++)l.push(0);l[p===1?n:0]=1;return l;}
  var lp=Math.log(p),lq=Math.log(1-p);
  for(j=0;j<=n;j++){if(j)c+=Math.log((n-j+1)/j);l.push(Math.exp(c+j*lp+(n-j)*lq));}
  return l;
}
function detalle(e){
  var n=numBin(e.n);if(isNaN(n)||n!==Math.floor(n)||n<1||n>1000)return {error:'n'};
  var p=numBin(e.p);if(isNaN(p)||p<0||p>1)return {error:'p'};
  var k=numBin(e.k);if(isNaN(k)||k!==Math.floor(k)||k<0||k>n)return {error:'k'};
  var l=probBin(n,p),a=0,b=0,j,v=n*p*(1-p);
  for(j=0;j<=k;j++)a+=l[j];
  for(j=k;j<=n;j++)b+=l[j];
  return {resultado:l[k],exacta:l[k],como_mucho:Math.min(1,a),al_menos:Math.min(1,b),media:n*p,varianza:v,desviacion:Math.sqrt(v)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
