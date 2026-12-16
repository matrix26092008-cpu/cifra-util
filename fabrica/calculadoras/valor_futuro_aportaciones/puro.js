/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/valor_futuro_aportaciones.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function capital(c0,a,i,n,momento){
  if(i===0)return c0+a*n;
  var f=Math.pow(1+i,n),an=a*(f-1)/i;
  if(momento==='inicio')an*=1+i;
  return c0*f+an;
}
function detalle(e){
  var c0=num(e.capital_inicial),a=num(e.aportacion),r=num(e.rentabilidad),y=num(e.anios);
  var m=(e.frecuencia===undefined||e.frecuencia===null||e.frecuencia==='')?12:num(e.frecuencia);
  var mo=(e.momento===undefined||e.momento===null||e.momento==='')?'final':e.momento;
  if(!(c0>=0&&c0<=1e10))return {error:'capital_inicial'};
  if(!(a>=0&&a<=1e9))return {error:'aportacion'};
  if(!(r>=-50&&r<=100))return {error:'rentabilidad'};
  if(!(y>=1&&y<=60&&y===Math.floor(y)))return {error:'anios'};
  if([1,2,4,12].indexOf(m)<0)return {error:'frecuencia'};
  if(mo!=='final'&&mo!=='inicio')return {error:'momento'};
  var i=r/100/m,fin=capital(c0,a,i,m*y,mo),ap=c0+a*m*y,tabla=[];
  for(var k=1;k<=y;k++)tabla.push({anio:k,aportado:c0+a*m*k,capital:capital(c0,a,i,m*k,mo)});
  return {capital_final:fin,total_aportado:ap,intereses:fin-ap,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.capital_final;}
