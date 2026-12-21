/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/potencias_raices.py */
function numPr(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function entPr(x,lo,hi){var v=numPr(x);return (!isNaN(v)&&Math.floor(v)===v&&v>=lo&&v<=hi)?v:NaN;}
function detalle(e){
  if(e.modo!=='potencia'&&e.modo!=='raiz')return {error:'modo'};
  var a=numPr(e.a);if(isNaN(a)||Math.abs(a)>1e12)return {error:'a'};
  var n,r;
  if(e.modo==='potencia'){
    n=entPr(e.n,-100,100);if(isNaN(n))return {error:'n'};
    if(a===0&&n<=0)return {error:'indef'};
    r=Math.pow(a,n);
    if(!isFinite(r)||Math.abs(r)>1e300||(r===0&&a!==0))return {error:'desborde'};
    if(r===0)r=0;
    return {resultado:r,exponente_negativo:n<0};
  }
  n=entPr(e.n,2,100);if(isNaN(n))return {error:'n'};
  if(a<0&&n%2===0)return {error:'raiz_par'};
  r=Math.pow(Math.abs(a),1/n);if(a<0)r=-r;
  var k=Math.round(r),entera=(a===Math.floor(a))&&Math.pow(k,n)===a;
  if(entera)r=k;
  if(r===0)r=0;
  return {resultado:r,raiz_entera:entera,inferior:entera?k:Math.floor(r+1e-12),superior:entera?k:Math.ceil(r-1e-12),comprobacion:Math.pow(r,n)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
