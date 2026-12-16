/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/calorias_diarias.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var PAL={sed:[1.40,1.69],act:[1.70,1.99],vig:[2.00,2.40]};
var LB_KG=0.45359237,IN_CM=2.54;
function detalle(e){
  var p=num(e.peso),a=num(e.altura),ed=num(e.edad);
  if(e.unidades==='imperial'){p=p*LB_KG;a=a*IN_CM;}
  if(!(e.sexo==='hombre'||e.sexo==='mujer'))return {error:'sexo'};
  if(!(p>=20&&p<=400))return {error:'peso'};
  if(!(a>=100&&a<=250))return {error:'altura'};
  if(!(ed>=19&&ed<=78&&ed===Math.floor(ed)))return {error:'edad'};
  var t=10*p+6.25*a-5*ed+(e.sexo==='hombre'?5:-161),d={tmb:t};
  Object.keys(PAL).forEach(function(k){d[k+'_min']=t*PAL[k][0];d[k+'_max']=t*PAL[k][1];});
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.tmb;}
