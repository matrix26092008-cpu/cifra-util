/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/hipoteca_cuota_francesa.py.
   Los errores son códigos (el nombre del campo); la pantalla los traduce en cada idioma. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var precio=num(e.precio),ahorro=num(e.ahorro),anios=num(e.anios),tin=num(e.tin);
  var conIngresos=!(e.ingresos===''||e.ingresos===null||e.ingresos===undefined),ingresos=num(e.ingresos),otras=(e.otras_deudas===''||e.otras_deudas===null||e.otras_deudas===undefined)?0:num(e.otras_deudas);
  if(!(precio>0))return {error:'precio'};
  if(!(ahorro>=0))return {error:'ahorro'};
  if(ahorro>precio)return {error:'ahorro_max'};
  if(!(anios>=1&&anios<=50))return {error:'anios'};
  if(!(tin>=0&&tin<=100))return {error:'tin'};
  if(conIngresos&&!(ingresos>0))return {error:'ingresos'};
  if(!(otras>=0))return {error:'otras_deudas'};
  var prestamo=precio-ahorro,n=Math.round(anios*12),i=tin/100/12,cuota;
  if(prestamo===0)cuota=0;else if(i===0)cuota=prestamo/n;else cuota=prestamo*i/(1-Math.pow(1+i,-n));
  var total=cuota*n,anual=[],saldo=prestamo,acum=0;
  for(var m=1;m<=n;m++){
    var interes=saldo*i;saldo=saldo+interes-cuota;acum+=interes;
    if(m%12===0||m===n)anual.push({anio:m/12,saldo:(m===n)?Math.max(0,saldo):saldo,intereses_acum:acum});
  }
  return {prestamo:prestamo,cuota:cuota,intereses_totales:total-prestamo,total_pagado:total,pct_financiado:prestamo/precio*100,meses:n,
    esfuerzo_pct:conIngresos?(cuota+otras)/ingresos*100:null,anual:anual};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota;}
