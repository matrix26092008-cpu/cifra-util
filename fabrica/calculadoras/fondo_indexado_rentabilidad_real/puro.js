/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/fondo_indexado_rentabilidad_real.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function capital(c0,a,r,meses){
  var i=Math.pow(1+r/100,1/12)-1;
  if(i===0)return c0+a*meses;
  var f=Math.pow(1+i,meses);
  return c0*f+a*(f-1)/i;
}
function detalle(e){
  var c0=num(e.capital_inicial),a=num(e.aportacion),r=num(e.rentabilidad),p=num(e.inflacion),y=num(e.anios);
  if(!(c0>=0&&c0<=1e10))return {error:'capital_inicial'};
  if(!(a>=0&&a<=1e9))return {error:'aportacion'};
  if(!(r>=-50&&r<=100))return {error:'rentabilidad'};
  if(!(p>=-10&&p<=50))return {error:'inflacion'};
  if(!(y>=1&&y<=60&&y===Math.floor(y)))return {error:'anios'};
  var fin=capital(c0,a,r,12*y),defl=Math.pow(1+p/100,y),tabla=[];
  for(var k=1;k<=y;k++){var c=capital(c0,a,r,12*k);tabla.push({anio:k,aportado:c0+a*12*k,nominal:c,real:c/Math.pow(1+p/100,k)});}
  return {valor_real:fin/defl,capital_final:fin,total_aportado:c0+a*12*y,perdida_inflacion:fin-fin/defl,
    tipo_real_bde:r-p,tipo_real_exacto:((1+r/100)/(1+p/100)-1)*100,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.valor_real;}
