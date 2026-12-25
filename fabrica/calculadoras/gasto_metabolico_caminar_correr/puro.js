/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/gasto_metabolico_caminar_correr.py
   Ecuaciones ACSM recogidas en Peterman et al. 2022 (doi:10.1016/j.ijcrp.2022.200154); kcal = MET × kg × h. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var KM_POR_MILLA=1.609344,KG_POR_LIBRA=0.45359237;
var LIMITES={caminar:[1,6,0.1,1.8],correr:[8,20,0.2,0.9]};
function detalle(e){
  var L=LIMITES[e.modo],sis=e.sistema===undefined?'metrico':e.sistema;
  if(!L)return {error:'modo'};
  if(sis!=='metrico'&&sis!=='imperial')return {error:'sistema'};
  var imp=sis==='imperial',kmh=num(e.velocidad)*(imp?KM_POR_MILLA:1),kg=num(e.peso)*(imp?KG_POR_LIBRA:1),g=num(e.pendiente),t=num(e.minutos);
  if(!(kmh>=L[0]&&kmh<=L[1]))return {error:'velocidad'};
  if(!(g>=0&&g<=15))return {error:'pendiente'};
  if(!(kg>=20&&kg<=300))return {error:'peso'};
  if(!(t>=1&&t<=600))return {error:'minutos'};
  var v=kmh*1000/60,vo2=L[2]*v+L[3]*v*g/100+3.5,met=vo2/3.5;
  return {kcal:met*kg*t/60,vo2:vo2,met:met,kcal_hora:met*kg,velocidad_kmh:kmh};
}
function calcular(e){var d=detalle(e);return d.error?null:d.kcal;}
