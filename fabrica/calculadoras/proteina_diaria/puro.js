/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/proteina_diaria.py. EFSA: PRI 0,83 g/kg/día, AR 0,66 g/kg/día (adultos). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var SITUACIONES={ninguna:[0,0],embarazo_1:[1,0.52],embarazo_2:[9,7.2],embarazo_3:[28,23],lactancia_0_6:[19,15],lactancia_6_mas:[13,10]};
function detalle(e){
  var p=num(e.peso_kg),s=(e.situacion===undefined||e.situacion===''||e.situacion===null)?'ninguna':e.situacion;
  if(!SITUACIONES.hasOwnProperty(s))return {error:'situacion'};
  if(!(p>=30&&p<=300))return {error:'peso_kg'};
  var x=SITUACIONES[s],pri=0.83*p+x[0];
  return {pri_g:pri,ar_g:0.66*p+x[1],extra_pri_g:x[0],pri_g_kg:pri/p};
}
function calcular(e){var d=detalle(e);return d.error?null:d.pri_g;}
