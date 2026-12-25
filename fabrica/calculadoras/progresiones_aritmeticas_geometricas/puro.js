/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/progresiones_aritmeticas_geometricas.py. */
function numPr(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=max)?v:NaN;
}
function detalle(e){
  var tipo=e.tipo===undefined?'arit':e.tipo;
  if(tipo!=='arit'&&tipo!=='geom')return {error:'tipo'};
  var a1=numPr(e.a1,1e12);if(isNaN(a1))return {error:'a1'};
  var p=numPr(e.p,1e6);if(isNaN(p))return {error:'p'};
  var n=numPr(e.n,1000);if(!(n>=1&&n===Math.floor(n)))return {error:'n'};
  if(tipo==='geom'){
    if(a1===0)return {error:'a1'};
    if(p===0)return {error:'p'};
    if(Math.log(Math.abs(a1))+n*Math.max(0,Math.log(Math.abs(p)))>660)return {error:'grande'};
  }
  function termino(k){return tipo==='arit'?a1+(k-1)*p:a1*Math.pow(p,k-1);}
  var an=termino(n),suma=tipo==='arit'?n*(a1+an)/2:(p===1?n*a1:a1*(Math.pow(p,n)-1)/(p-1)),primeros=[];
  for(var k=1;k<=Math.min(n,10);k++)primeros.push(termino(k));
  return {resultado:an,suma:suma,n:n,primeros:primeros};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
