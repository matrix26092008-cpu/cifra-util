/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distribucion_poisson.py. */
function numPoi(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function probPoi(lam,hasta){
  var l=[],j,lp=-lam;
  for(j=0;j<=hasta;j++){if(j)lp+=Math.log(lam/j);l.push(Math.exp(lp));}
  return l;
}
function detalle(e){
  var lam=numPoi(e.lam);if(isNaN(lam)||lam<=0||lam>1000)return {error:'lam'};
  var k=numPoi(e.k);if(isNaN(k)||k!==Math.floor(k)||k<0||k>2000)return {error:'k'};
  var l=probPoi(lam,Math.max(k,Math.ceil(lam))+Math.ceil(40*Math.sqrt(lam))+60),a=0,b=0,c=0,j;
  for(j=0;j<=k;j++)a+=l[j];
  for(j=k;j<l.length;j++){b+=l[j];if(j>k)c+=l[j];}
  return {resultado:l[k],exacta:l[k],como_mucho:Math.min(1,a),al_menos:Math.min(1,b),mas_de:Math.min(1,c),media:lam,varianza:lam,desviacion:Math.sqrt(lam)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
