/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/hipoteca_cuota_francesa.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var precio=num(e.precio),ahorro=num(e.ahorro),anios=num(e.anios),tin=num(e.tin);
  if(!(precio>0))return {error:'Escribe el precio de la vivienda (mayor que 0).'};
  if(!(ahorro>=0))return {error:'Escribe el ahorro que aportas (0 si no aportas nada).'};
  if(ahorro>precio)return {error:'El ahorro aportado no puede superar el precio de la vivienda.'};
  if(!(anios>=1&&anios<=50))return {error:'Los años deben estar entre 1 y 50.'};
  if(!(tin>=0&&tin<=100))return {error:'El TIN debe estar entre 0 y 100 %.'};
  var prestamo=precio-ahorro,n=Math.round(anios*12),i=tin/100/12,cuota;
  if(prestamo===0)cuota=0;else if(i===0)cuota=prestamo/n;else cuota=prestamo*i/(1-Math.pow(1+i,-n));
  var total=cuota*n;
  return {prestamo:prestamo,cuota:cuota,intereses_totales:total-prestamo,total_pagado:total,pct_financiado:prestamo/precio*100,meses:n};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota;}
