/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distribucion_geometrica.py. */
function numGeo(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function detalle(e){
  var p=numGeo(e.p);if(isNaN(p)||p<0.000001||p>1)return {error:'p'};
  var k=numGeo(e.k);if(isNaN(k)||k!==Math.floor(k)||k<1||k>1000000)return {error:'k'};
  var q=1-p,exacta=Math.pow(q,k-1)*p,v=q/(p*p);
  return {resultado:exacta,exacta:exacta,como_mucho:1-Math.pow(q,k),al_menos:Math.pow(q,k-1),media:1/p,varianza:v,desviacion:Math.sqrt(v),fracasos_media:q/p};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
