/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/amortizacion_anticipada.py. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function cuotaDe(c,i,n){return c<=0?0:(i===0?c/n:c*i/(1-Math.pow(1+i,-n)));}
function simular(c,i,cuota,nmax){
  var saldo=c,intereses=0,meses=0,saldos=[c];
  while(saldo>0.005&&meses<nmax){
    meses++;var it=saldo*i;intereses+=it;saldo=saldo+it-cuota;if(saldo<0.005)saldo=0;
    if(meses%12===0)saldos.push(saldo);
  }
  if(meses%12!==0)saldos.push(saldo);
  return {meses:meses,intereses:intereses,saldos:saldos};
}
function detalle(e){
  var capital=num(e.capital),meses=num(e.meses),tin=num(e.tin),am=num(e.amortiza);
  if(!(capital>0))return {error:'capital'};
  if(!(meses>=1&&meses<=600))return {error:'meses'};
  if(!(tin>=0&&tin<=100))return {error:'tin'};
  if(!(am>=0))return {error:'amortiza'};
  if(am>capital)return {error:'amortiza_max'};
  var n=Math.round(meses),i=tin/100/12,cuota=cuotaDe(capital,i,n),resto=capital-am;
  var a=simular(capital,i,cuota,n+1),cuotaA=cuotaDe(resto,i,n),b=simular(resto,i,cuotaA,n+1),c=simular(resto,i,cuota,n+1);
  return {cuota_actual:cuota,meses_actual:a.meses,intereses_actual:a.intereses,capital_restante:resto,
    cuota_nueva:cuotaA,intereses_cuota:b.intereses,ahorro_cuota:a.intereses-b.intereses,reduccion_cuota:cuota-cuotaA,
    meses_nuevos:c.meses,meses_ahorrados:a.meses-c.meses,intereses_plazo:c.intereses,ahorro_plazo:a.intereses-c.intereses,
    saldos_actual:a.saldos,saldos_cuota:b.saldos,saldos_plazo:c.saldos};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ahorro_plazo;}
