/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/indice_masa_corporal.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var LB_KG=0.45359237,IN_CM=2.54;
function detalle(e){
  var p=num(e.peso),a=num(e.altura),ed=num(e.edad);
  if(e.unidades==='imperial'){p=p*LB_KG;a=a*IN_CM;}
  if(!(p>=20&&p<=500))return {error:'peso'};
  if(!(a>=100&&a<=250))return {error:'altura'};
  if(!(ed>=18&&ed<=120&&ed===Math.floor(ed)))return {error:'edad'};
  var imc=Math.round(p*10000/(a*a)*1e9)/1e9,cat=imc<18.5?0:imc<25?1:imc<30?2:3,h2=a*a/10000;
  return {imc:imc,categoria:cat,peso_min:18.5*h2,peso_max:25*h2,peso_min_lb:18.5*h2/LB_KG,peso_max_lb:25*h2/LB_KG};
}
function calcular(e){var d=detalle(e);return d.error?null:d.imc;}
