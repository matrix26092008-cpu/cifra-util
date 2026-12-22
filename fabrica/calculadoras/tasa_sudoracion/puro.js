/* Cálculo puro (sin DOM), en kg y litros. Misma lógica que fabrica/formulas/tasa_sudoracion.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function r9(x){return Math.round(x*1e9)/1e9;}
function detalle(e){
  var a=num(e.peso_antes),b=num(e.peso_despues),l=num(e.liquido),o=num(e.orina),t=num(e.duracion);
  if(!(a>=30&&a<=300))return {error:'peso_antes'};
  if(!(b>=30&&b<=300))return {error:'peso_despues'};
  if(!(l>=0&&l<=20))return {error:'liquido'};
  if(!(o>=0&&o<=5))return {error:'orina'};
  if(!(t>=10&&t<=1440))return {error:'duracion'};
  var s=r9(a-b+l-o);
  if(s<0)return {error:'negativo'};
  var p=r9((a-b)/a*100);
  return {tasa:s/(t/60),sudor:s,perdida_pct:p,supera:p>2?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.tasa;}
