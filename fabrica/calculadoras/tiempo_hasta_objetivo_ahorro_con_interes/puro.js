/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tiempo_hasta_objetivo_ahorro_con_interes.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var o=num(e.objetivo),c0=num(e.capital_actual),a=num(e.aportacion_mensual),r=num(e.rentabilidad);
  if(!(o>0&&o<=1e10))return {error:'objetivo'};
  if(!(c0>=0&&c0<=1e10))return {error:'capital_actual'};
  if(!(a>=0&&a<=1e10))return {error:'aportacion_mensual'};
  if(!(r>=-50&&r<=100))return {error:'rentabilidad'};
  var i=r/100/12,cap=c0,m=0,serie=[c0];
  while(cap<o-1e-9&&m<1200){cap=cap*(1+i)+a;m++;serie.push(cap);}
  if(cap<o-1e-9)return {error:'inalcanzable'};
  var ap=c0+a*m,tabla=[];
  for(var k=1;k<=Math.floor((m+11)/12);k++){var mm=Math.min(12*k,m);tabla.push({anio:k,aportado:c0+a*mm,capital:serie[mm]});}
  return {meses:m,anios_completos:Math.floor(m/12),meses_sueltos:m%12,total_aportado:ap,intereses:cap-ap,capital_final:cap,ya_alcanzado:m===0,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.meses;}
