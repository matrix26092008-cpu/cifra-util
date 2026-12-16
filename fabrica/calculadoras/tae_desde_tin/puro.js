/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tae_desde_tin.py.
   Con comisiones la TAE se resuelve por bisección (200 pasos), igual que en Python. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function vp(x,cuota,n,p){var s=0;for(var k=1;k<=n;k++)s+=cuota*Math.pow(1+x,-k/p);return s;}
function detalle(e){
  var importe=num(e.importe),anios=num(e.anios),tin=num(e.tin),com=(e.comisiones===''||e.comisiones===null||e.comisiones===undefined)?0:num(e.comisiones);
  var p=(e.pagos_anio===''||e.pagos_anio===null||e.pagos_anio===undefined)?12:num(e.pagos_anio);
  if(!(importe>0))return {error:'importe'};
  if(!(anios>0&&anios<=50))return {error:'anios'};
  if(!(tin>=0&&tin<=100))return {error:'tin'};
  if(!(com>=0&&com<importe))return {error:'comisiones'};
  if([1,2,4,12].indexOf(p)<0)return {error:'pagos_anio'};
  var n=Math.round(anios*p);if(n<1)return {error:'anios'};
  var i=tin/100/p,cuota=(i===0)?importe/n:importe*i/(1-Math.pow(1+i,-n)),neto=importe-com,taeSin=Math.pow(1+i,p)-1,x;
  if(com===0)x=taeSin;
  else{
    var lo=0,hi=1;while(vp(hi,cuota,n,p)>neto)hi*=2;
    for(var j=0;j<200;j++){var mid=(lo+hi)/2;if(vp(mid,cuota,n,p)>neto)lo=mid;else hi=mid;}
    x=(lo+hi)/2;
  }
  var tot=cuota*n;
  return {tae:x*100,tae_sin_comisiones:taeSin*100,tin:tin,cuota:cuota,n_cuotas:n,intereses:tot-importe,coste_total:tot-importe+com,total_pagado:tot+com,neto_recibido:neto};
}
function calcular(e){var d=detalle(e);return d.error?null:d.tae;}
