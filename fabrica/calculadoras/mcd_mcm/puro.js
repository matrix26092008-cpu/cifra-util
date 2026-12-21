/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/mcd_mcm.py */
function entMc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&v>=1&&v<=1000000?v:NaN;
}
function detalle(e){
  var a=entMc(e.a);if(isNaN(a))return {error:'a'};
  var b=entMc(e.b);if(isNaN(b))return {error:'b'};
  var x=a,y=b,t;while(y){t=x%y;x=y;y=t;}
  return {mcd:x,mcm:a/x*b,a_entre_mcd:a/x,b_entre_mcd:b/x,coprimos:x===1};
}
function calcular(e){var d=detalle(e);return d.error?null:d.mcd;}
