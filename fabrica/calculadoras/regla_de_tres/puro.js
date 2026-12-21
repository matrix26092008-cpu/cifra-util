/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/regla_de_tres.py */
function numR3(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e9?v:NaN;
}
function detalle(e){
  if(e.tipo!=='directa'&&e.tipo!=='inversa')return {error:'tipo'};
  var a=numR3(e.a);if(isNaN(a))return {error:'a'};
  var b=numR3(e.b);if(isNaN(b))return {error:'b'};
  var c=numR3(e.c);if(isNaN(c))return {error:'c'};
  var x,k;
  if(e.tipo==='directa'){x=b*c/a;k=b/a;}else{x=a*b/c;k=a*b;}
  return {resultado:x,constante:k,razon:c/a,cambio_pct:(x/b-1)*100};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
