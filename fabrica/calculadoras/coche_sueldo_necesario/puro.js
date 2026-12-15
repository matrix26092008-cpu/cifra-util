/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coche_sueldo_necesario.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function cuotaDe(p,tin,anios){var n=Math.round(anios*12),i=tin/100/12;if(p===0)return 0;return i===0?p/n:p*i/(1-Math.pow(1+i,-n));}
function prestamoDe(c,tin,anios){var n=Math.round(anios*12),i=tin/100/12;return i===0?c*n:c*(1-Math.pow(1+i,-n))/i;}
function detalle(e){
  var modo=e.modo,ent=num(e.entrada),anios=num(e.anios),tin=num(e.tin),seg=num(e.seguro),com=num(e.combustible),man=num(e.mantenimiento),pct=num(e.pct_ingresos);
  if(modo!=='directo'&&modo!=='inverso')return {error:'Elige un modo de cálculo.'};
  if(!(pct>0&&pct<=100))return {error:'Elige el porcentaje de tus ingresos que quieres dedicar al coche (entre 1 y 100).'};
  if(!(ent>=0))return {error:'Escribe la entrada que pones (0 si no pones nada).'};
  if(!(anios>=1&&anios<=20))return {error:'Los años del préstamo deben estar entre 1 y 20.'};
  if(!(tin>=0&&tin<=100))return {error:'El TIN debe estar entre 0 y 100 %.'};
  if(!(seg>=0&&com>=0&&man>=0))return {error:'Los gastos mensuales no pueden ser negativos (pon 0 si no los quieres contar).'};
  var gastos=seg+com+man;
  if(modo==='directo'){
    var precio=num(e.precio);
    if(!(precio>0))return {error:'Escribe el precio del coche (mayor que 0).'};
    if(ent>precio)return {error:'La entrada no puede superar el precio del coche.'};
    var prestamo=precio-ent,cuota=cuotaDe(prestamo,tin,anios),coste=cuota+gastos;
    return {prestamo:prestamo,cuota:cuota,gastos:gastos,coste_mensual:coste,sueldo_necesario:coste/(pct/100)};
  }
  var sueldo=num(e.sueldo);
  if(!(sueldo>0))return {error:'Escribe tu sueldo neto mensual (mayor que 0).'};
  var presupuesto=sueldo*pct/100,cmax=Math.max(0,presupuesto-gastos),pmax=prestamoDe(cmax,tin,anios);
  return {presupuesto_mensual:presupuesto,gastos:gastos,cuota_maxima:cmax,prestamo_maximo:pmax,precio_maximo:pmax+ent};
}
function calcular(e){var d=detalle(e);return d.error?null:(e.modo==='directo'?d.sueldo_necesario:d.precio_maximo);}
