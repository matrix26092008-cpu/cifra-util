/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/logaritmo.py. */
function numLog(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&v>0&&v<=1e15)?v:NaN;
}
function limpioLog(y){var r=Math.floor(y+0.5);return Math.abs(y-r)<1e-12?r+0:y;}
function detalle(e){
  var base=e.base===undefined?'10':String(e.base);
  if(base!=='10'&&base!=='e'&&base!=='2'&&base!=='otra')return {error:'base'};
  var x=numLog(e.x);if(isNaN(x))return {error:'x'};
  var b=base==='10'?10:base==='2'?2:Math.E;
  if(base==='otra'){b=numLog(e.b);if(isNaN(b)||Math.abs(b-1)<1e-6)return {error:'b'};}
  var y=b===10?Math.log10(x):b===2?Math.log2(x):Math.log(x)/Math.log(b);
  y=limpioLog(y);
  return {resultado:y,base_usada:b,ln:limpioLog(Math.log(x)),log10:limpioLog(Math.log10(x)),log2:limpioLog(Math.log2(x))};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
