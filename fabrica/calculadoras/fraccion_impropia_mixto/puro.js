/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/fraccion_impropia_mixto.py */
var LIM_NUM=1e9,LIM_DEN=1e6,LIM_ENT=1e6;
function entFm(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.floor(v)===v&&v>=lo&&v<=hi)?v:NaN;
}
function mcdFm(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function detalle(e){
  var n,d,q,r,g;
  if(e.modo==='impropia'){
    n=entFm(e.numerador,0,LIM_NUM);if(isNaN(n))return {error:'numerador'};
    d=entFm(e.denominador,1,LIM_DEN);if(isNaN(d))return {error:'denominador'};
    r=n%d;q=(n-r)/d;
  }else if(e.modo==='mixto'){
    q=entFm(e.entero,0,LIM_ENT);if(isNaN(q))return {error:'entero'};
    d=entFm(e.denominador,1,LIM_DEN);if(isNaN(d))return {error:'denominador'};
    r=entFm(e.parte,0,d-1);if(isNaN(r))return {error:'parte'};
    n=q*d+r;
  }else return {error:'modo'};
  g=r?mcdFm(r,d):d;
  return {modo:e.modo,entero:q,resto:r,denominador:d,numerador_impropio:n,mcd:g,resto_reducido:r/g,denominador_reducido:d/g,
    decimal:n/d,es_entero:r===0,es_impropia:n>=d};
}
function calcular(e){var d=detalle(e);return d.error?null:(e.modo==='impropia'?d.entero:d.numerador_impropio);}
