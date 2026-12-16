/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/deposito_plazo_fijo.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function intereses(c,t,clase,m){
  if(clase==='tae')return c*(Math.pow(1+t/100,m/12)-1);
  return c*t/100*m/12;
}
function detalle(e){
  var c=num(e.capital),t=num(e.tipo),clase=e.clase,m=num(e.plazo_meses);
  if(!(c>0&&c<=1e9))return {error:'capital'};
  if(!(t>=0&&t<=100))return {error:'tipo'};
  if(clase!=='tae'&&clase!=='tin')return {error:'clase'};
  if(!(m>=1&&m<=120&&m===Math.floor(m)))return {error:'plazo_meses'};
  var i=intereses(c,t,clase,m),tae=(clase==='tae')?t:(Math.pow(1+t/100*m/12,12/m)-1)*100,tabla=[];
  for(var k=1;k<=m;k++)tabla.push({mes:k,intereses:intereses(c,t,clase,k)});
  return {intereses_brutos:i,total_bruto:c+i,rentabilidad_total:i/c*100,tae_equivalente:tae,tabla:tabla};
}
function calcular(e){var d=detalle(e);return d.error?null:d.intereses_brutos;}
