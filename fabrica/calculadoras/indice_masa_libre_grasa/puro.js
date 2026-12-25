/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/indice_masa_libre_grasa.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var p=num(e.peso),a=num(e.altura),g=num(e.grasa),ed=num(e.edad);
  if(!(p>=30&&p<=300))return {error:'peso'};
  if(!(a>=120&&a<=230))return {error:'altura'};
  if(!(g>=2&&g<=70))return {error:'grasa'};
  if(!(ed>=18&&ed<=99&&ed===Math.floor(ed)))return {error:'edad'};
  var h=a/100,m=p*(1-g/100),i=m/(h*h);
  return {ffmi:i,ffmi_normalizado:i+6.3*(1.80-h),masa_magra:m,masa_grasa:p-m};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ffmi;}
