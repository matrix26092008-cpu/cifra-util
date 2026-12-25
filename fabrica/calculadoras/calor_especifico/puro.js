/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/calor_especifico.py. */
function numCal(x,k){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);
  if(!isFinite(n)||Math.abs(n)>1e12||((k==='m'||k==='c')&&n<=0))return NaN;
  return n;
}
function detalle(e){
  var m=e.modo,todas=['q','m','c','dt'],x={},j,k,div;
  if(todas.indexOf(m)<0)return {error:'modo'};
  for(j=0;j<4;j++){k=todas[j];if(k===m)continue;x[k]=numCal(e[k],k);if(isNaN(x[k]))return {error:k};}
  if(m==='q')x.q=x.m*x.c*x.dt;
  else if(m==='dt'){div=x.m*x.c;if(div===0)return {error:'m'};x.dt=x.q/div;}
  else{
    if(x.q===0||x.dt===0||(x.q>0)!==(x.dt>0))return {error:'signo'};
    div=x[m==='m'?'c':'m']*x.dt;if(div===0)return {error:'signo'};
    x[m]=x.q/div;
  }
  for(j=0;j<4;j++){k=todas[j];if(!isFinite(x[k]))return {error:'rango'};x[k]=x[k]+0;}
  if((m==='m'||m==='c')&&x[m]===0)return {error:'rango'};
  x.resultado=x[m];x.kj=x.q/1000;
  return x;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
