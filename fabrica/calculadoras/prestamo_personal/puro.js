/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/prestamo_personal.py. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var importe=num(e.importe),meses=num(e.meses),tin=num(e.tin),com=(e.comision===''||e.comision===null||e.comision===undefined)?0:num(e.comision);
  if(!(importe>0))return {error:'importe'};
  if(!(meses>=1&&meses<=600))return {error:'meses'};
  if(!(tin>=0&&tin<=100))return {error:'tin'};
  if(!(com>=0))return {error:'comision'};
  var n=Math.round(meses),i=tin/100/12,cuota=(i===0)?importe/n:importe*i/(1-Math.pow(1+i,-n)),total=cuota*n;
  var anual=[],saldo=importe,ia=0,ca=0;
  for(var m=1;m<=n;m++){
    var interes=saldo*i,capital=cuota-interes;saldo-=capital;ia+=interes;ca+=capital;
    if(m%12===0||m===n){anual.push({anio:Math.floor((m+11)/12),intereses:ia,capital:ca,saldo:(m===n)?Math.max(0,saldo):saldo});ia=0;ca=0;}
  }
  return {cuota:cuota,n_cuotas:n,intereses_totales:total-importe,total_cuotas:total,comision:com,coste_total:total-importe+com,total_pagado:total+com,anual:anual};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota;}
