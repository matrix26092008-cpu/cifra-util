/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/reparto_gastos_compartidos.py.
   Código Civil art. 393: se presumen iguales las porciones de los partícipes: cuota = total / n; saldo = pagado − cuota. */
function esNum(x){return typeof x==='number'&&x===x&&isFinite(x);}
function detalle(e){
  var EPS=0.005,LIM=1e7,n=e.personas,pagos=e.pagos,k,i,j,m;
  if(typeof n==='string'&&n!=='')n=Number(n);
  if(!(esNum(n)&&n>=2&&n<=8&&n===Math.floor(n)))return {error:'personas'};
  if(!Array.isArray(pagos)||pagos.length!==n)return {error:'pagos'};
  var p=[];
  for(k=0;k<n;k++){
    var x=pagos[k];if(typeof x==='string'&&x!=='')x=Number(x);
    if(!(esNum(x)&&x>=0&&x<=LIM))return {error:'pagos'};
    p.push(x);
  }
  var total=0;for(k=0;k<n;k++)total+=p[k];
  if(!(total>0))return {error:'total'};
  var cuota=total/n,saldos=p.map(function(v){return v-cuota;}),deu=[],acr=[];
  saldos.forEach(function(s,idx){if(s<-EPS)deu.push([idx,-s]);else if(s>EPS)acr.push([idx,s]);});
  var orden=function(a,b){return (b[1]-a[1])||(a[0]-b[0]);};
  deu.sort(orden);acr.sort(orden);
  var liq=[];i=0;j=0;
  while(i<deu.length&&j<acr.length){
    m=Math.min(deu[i][1],acr[j][1]);
    liq.push({de:deu[i][0]+1,a:acr[j][0]+1,importe:m});
    deu[i][1]-=m;acr[j][1]-=m;
    if(deu[i][1]<=EPS)i++;
    if(acr[j][1]<=EPS)j++;
  }
  var tt=0,ms=-Infinity;liq.forEach(function(t){tt+=t.importe;});saldos.forEach(function(s){if(s>ms)ms=s;});
  return {total:total,cuota:cuota,personas:p.map(function(v,idx){return {persona:idx+1,pagado:v,saldo:saldos[idx]};}),
    transferencias:liq,n_transferencias:liq.length,importe_transferido:tt,mayor_saldo:ms};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota;}
