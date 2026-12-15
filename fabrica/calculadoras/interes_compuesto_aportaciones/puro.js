/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/interes_compuesto_aportaciones.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function capital(c0,a,r,meses){
  var i=r/100/12;
  if(i===0)return c0+a*meses;
  var f=Math.pow(1+i,meses);
  return c0*f+a*(f-1)/i;
}
function detalle(e){
  var c0=num(e.capital_inicial),a=num(e.aportacion_mensual),r=num(e.rentabilidad),t=num(e.anios);
  if(!(c0>=0))return {error:'Escribe el capital inicial (0 si empiezas de cero).'};
  if(!(a>=0))return {error:'Escribe la aportación mensual (0 si no aportas).'};
  if(!(r>=-50&&r<=100))return {error:'La rentabilidad supuesta debe estar entre -50 % y 100 %.'};
  if(!(t>=1&&t<=80&&t===Math.floor(t)))return {error:'Los años deben ser un número entero entre 1 y 80.'};
  var tabla=[];
  for(var k=1;k<=t;k++)tabla.push({anio:k,aportado:c0+a*12*k,capital:capital(c0,a,r,k*12)});
  var fin=capital(c0,a,r,t*12),ap=c0+a*12*t;
  return {capital_final:fin,total_aportado:ap,intereses:fin-ap,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.capital_final;}
