/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ahorro_objetivo.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function capital(c0,a,i,meses){
  if(i===0)return c0+a*meses;
  var f=Math.pow(1+i,meses);
  return c0*f+a*(f-1)/i;
}
function detalle(e){
  var o=num(e.objetivo),c0=num(e.capital_actual),r=num(e.rentabilidad),y=num(e.anios);
  if(!(o>0&&o<=1e10))return {error:'objetivo'};
  if(!(c0>=0&&c0<=1e10))return {error:'capital_actual'};
  if(!(r>=-50&&r<=100))return {error:'rentabilidad'};
  if(!(y>=1&&y<=60&&y===Math.floor(y)))return {error:'anios'};
  var n=y*12,i=r/100/12,f=Math.pow(1+i,n),a;
  if(i===0)a=(o-c0)/n;else a=(o-c0*f)*i/(f-1);
  a=Math.max(0,a);
  var fin=capital(c0,a,i,n),ap=c0+a*n,tabla=[];
  for(var k=1;k<=y;k++)tabla.push({anio:k,aportado:c0+a*12*k,capital:capital(c0,a,i,12*k)});
  return {aportacion_mensual:a,total_aportado:ap,intereses:fin-ap,capital_final:fin,ya_alcanzado:a===0,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.aportacion_mensual;}
