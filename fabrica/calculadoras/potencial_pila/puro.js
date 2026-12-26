/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/potencial_pila.py. */
function numVal(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean'||(typeof x==='string'&&x.trim()===''))return NaN;
  var v=Number(x);return isFinite(v)&&v>=-10&&v<=10?v:NaN;
}
function detalle(e){
  var ec=numVal(e.ec);if(isNaN(ec))return {error:'ec'};
  var ea=numVal(e.ea);if(isNaN(ea))return {error:'ea'};
  var d=ec-ea;if(Math.abs(d)<1e-9)d=0;
  return {e:d,signo:d>0?1:(d<0?-1:0),resultado:d};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
