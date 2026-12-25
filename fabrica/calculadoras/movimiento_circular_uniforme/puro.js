/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/movimiento_circular_uniforme.py. */
function numMc(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=max?v:NaN;
}
function detalle(e){
  var dato=e.dato;if(['w','v','per','hz'].indexOf(dato)<0)return {error:'dato'};
  var r=numMc(e.r,1e15);if(isNaN(r))return {error:'r'};
  var x=numMc(e[dato],dato==='per'?1e15:1e12);if(isNaN(x))return {error:dato};
  var omega=dato==='w'?x:dato==='v'?x/r:dato==='per'?2*Math.PI/x:2*Math.PI*x;
  var masa=null;
  if(!(e.m===''||e.m===null||e.m===undefined)){masa=numMc(e.m,1e30);if(isNaN(masa))return {error:'m'};}
  var ac=omega*omega*r;
  var res={resultado:ac,omega:omega,velocidad:omega*r,periodo:2*Math.PI/omega,frecuencia:omega/(2*Math.PI),aceleracion:ac,fuerza:masa===null?null:masa*ac};
  for(var k in res){if(res[k]!==null&&!(isFinite(res[k])&&res[k]>0))return {error:'rango'};}
  return res;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
