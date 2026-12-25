/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/poligono_regular.py */
function numPg(x,min,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=min&&v<=max?v:NaN;
}
function detalle(e){
  var n=numPg(e.n,3,1000);if(isNaN(n)||n!==Math.floor(n))return {error:'n'};
  var l=numPg(e.lado,1e-6,1e9);if(isNaN(l))return {error:'lado'};
  var ap=l/(2*Math.tan(Math.PI/n)),p=n*l;
  return {interior:(n-2)*180/n,exterior:360/n,central:360/n,suma:(n-2)*180,perimetro:p,apotema:ap,radio:l/(2*Math.sin(Math.PI/n)),area:p*ap/2};
}
function calcular(e){var d=detalle(e);return d.error?null:d.interior;}
