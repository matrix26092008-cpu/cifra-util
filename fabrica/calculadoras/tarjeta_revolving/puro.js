/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tarjeta_revolving.py (hipótesis del simulador de tarjetas
   revolving del Banco de España: cuotas iguales mensuales, sin nuevas disposiciones). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var MAX_MESES=1200;
function tasaMensual(tipo,es){return es==='tae'?Math.pow(1+tipo/100,1/12)-1:tipo/100/12;}
function validar(e){
  var deuda=num(e.deuda),cuota=num(e.cuota),tipo=num(e.tipo),es=(e.tipo_es===''||e.tipo_es===null||e.tipo_es===undefined)?'tin':e.tipo_es;
  if(!(deuda>0))return {error:'deuda'};
  if(!(cuota>0))return {error:'cuota'};
  if(!(tipo>=0&&tipo<=100))return {error:'tipo'};
  if(es!=='tin'&&es!=='tae')return {error:'tipo_es'};
  var i=tasaMensual(tipo,es);
  if(cuota<=deuda*i)return {error:'cuota'};
  return {deuda:deuda,cuota:cuota,i:i};
}
function serie(e){
  var v=validar(e);if(v.error)return v;
  var saldo=v.deuda,s=[saldo];
  while(saldo>1e-7){
    if(s.length>MAX_MESES)return {error:'plazo'};
    var interes=saldo*v.i;saldo=saldo+interes-Math.min(v.cuota,saldo+interes);s.push(saldo>1e-7?saldo:0);
  }
  return {saldos:s};
}
function detalle(e){
  var v=validar(e);if(v.error)return v;
  var saldo=v.deuda,meses=0,intereses=0,ultima=0;
  while(saldo>1e-7){
    meses++;if(meses>MAX_MESES)return {error:'plazo'};
    var interes=saldo*v.i,pago=Math.min(v.cuota,saldo+interes);
    saldo=saldo+interes-pago;intereses+=interes;ultima=pago;
  }
  return {meses:meses,anios:meses/12,intereses:intereses,total_pagado:v.deuda+intereses,ultima_cuota:ultima,interes_mes1:v.deuda*v.i,
    amortiza_mes1:v.cuota-v.deuda*v.i,pct_intereses:intereses/(v.deuda+intereses)*100};
}
function calcular(e){var d=detalle(e);return d.error?null:d.meses;}
