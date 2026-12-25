/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/proporcionalidad_inversa_repartos.py */
function numRp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=1e-6&&v<=1e9?v:NaN;
}
function detalle(e){
  var m=e.modo===undefined?'directo':e.modo;
  if(m!=='directo'&&m!=='inverso')return {error:'modo'};
  var t=numRp(e.total);if(isNaN(t))return {error:'total'};
  var v=e.valores;if(!Array.isArray(v)||v.length<2||v.length>6)return {error:'valores'};
  var pesos=[],suma=0,i;
  for(i=0;i<v.length;i++){var x=numRp(v[i]);if(isNaN(x))return {error:'valores'};pesos.push(m==='directo'?x:1/x);suma+=pesos[i];}
  var d={suma:suma,constante:t/suma};
  for(i=0;i<pesos.length;i++)d['parte'+(i+1)]=t*pesos[i]/suma;
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.parte1;}
