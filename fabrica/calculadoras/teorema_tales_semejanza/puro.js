/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/teorema_tales_semejanza.py */
function numTs(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=1e-6&&v<=1e9?v:NaN;
}
function detalle(e){
  var a=numTs(e.a);if(isNaN(a))return {error:'a'};
  var a2=numTs(e.a2);if(isNaN(a2))return {error:'a2'};
  var b=numTs(e.b);if(isNaN(b))return {error:'b'};
  var k=a2/a;
  return {b2:b*a2/a,k:k,k2:k*k,k3:k*k*k};
}
function calcular(e){var d=detalle(e);return d.error?null:d.b2;}
