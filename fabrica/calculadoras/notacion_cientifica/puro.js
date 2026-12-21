/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/notacion_cientifica.py */
function numNc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function detalle(e){
  if(e.modo!=='a_cientifica'&&e.modo!=='a_decimal')return {error:'modo'};
  var v,m,k;
  if(e.modo==='a_cientifica'){
    v=numNc(e.valor);if(isNaN(v))return {error:'valor'};
    if(v===0)return {error:'cero'};
    if(Math.abs(v)>1e50||Math.abs(v)<1e-50)return {error:'valor'};
  }else{
    m=numNc(e.mantisa);if(isNaN(m))return {error:'mantisa'};
    if(m===0)return {error:'cero'};
    if(Math.abs(m)<1e-4||Math.abs(m)>1e9)return {error:'mantisa'};
    k=numNc(e.exponente);if(isNaN(k)||Math.floor(k)!==k||Math.abs(k)>50)return {error:'exponente'};
    v=Number(String(m)+'e'+k);
    if(!isFinite(v)||Math.abs(v)>1e50||Math.abs(v)<1e-50)return {error:'desborde'};
  }
  var t=Math.abs(v).toExponential().split('e'),dig=t[0].replace('.',''),ex=parseInt(t[1],10);
  var mant=Number(t[0])*(v<0?-1:1);
  return {valor:v,mantisa:mant,exponente:ex,cifras:dig.length,digitos:dig};
}
function calcular(e){var d=detalle(e);return d.error?null:d.exponente;}
