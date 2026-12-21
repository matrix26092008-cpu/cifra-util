/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/cargas_porcentaje_1rm.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var PORCENTAJES=[100,95,90,85,80,75,70,65,60,55,50];
function repsAl(p){
  if(p===100)return {ep:1,br:1,me:1};
  if(p<75)return {ep:null,br:null,me:null};
  var ep=30*(100/p-1),br=37-36*p/100;
  return {ep:ep,br:br,me:(ep+br)/2};
}
function redondear(x,paso){return paso===0?x:Math.floor(x/paso+0.5)*paso;}
function detalle(e){
  var rm=num(e.rm),p=num(e.porcentaje),red=(e.redondeo===undefined||e.redondeo===''||e.redondeo===null)?0:num(e.redondeo);
  if(!(rm>0))return {error:'rm'};
  if(!(p>=40&&p<=100&&p===Math.floor(p)))return {error:'porcentaje'};
  if(!(red>=0))return {error:'redondeo'};
  var s=repsAl(p);
  return {peso:redondear(rm*p/100,red),peso_exacto:rm*p/100,reps_epley:s.ep,reps_brzycki:s.br,reps:s.me,
    tabla:PORCENTAJES.map(function(q){var r=repsAl(q);return {pct:q,peso:redondear(rm*q/100,red),reps_epley:r.ep,reps_brzycki:r.br,reps:r.me};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.peso;}
