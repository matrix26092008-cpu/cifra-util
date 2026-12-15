/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/repeticion_maxima_1rm.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var PORCENTAJES=[100,95,90,85,80,75,70,65,60,55,50];
function detalle(e){
  var w=num(e.peso),r=num(e.repeticiones);
  if(!(w>0))return {error:'Escribe el peso levantado (mayor que 0).'};
  if(!(r>=1&&r<=10&&r===Math.floor(r)))return {error:'Las fórmulas solo valen de forma aproximada hasta 10 repeticiones: escribe un número entero entre 1 y 10.'};
  var ep=w*(1+r/30),br=w*36/(37-r),me=(ep+br)/2;
  return {epley:ep,brzycki:br,media:me,tabla:PORCENTAJES.map(function(p){return {pct:p,peso:me*p/100};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.media;}
