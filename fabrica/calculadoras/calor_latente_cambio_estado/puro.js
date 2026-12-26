/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/calor_latente_cambio_estado.py. */
function numLat(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);
  return (!isFinite(n)||n<=0||n>1e12)?NaN:n;
}
function detalle(e){
  var m=e.modo,todas=['q','m','l'],x={},j,k;
  if(todas.indexOf(m)<0)return {error:'modo'};
  for(j=0;j<3;j++){k=todas[j];if(k===m)continue;x[k]=numLat(e[k]);if(isNaN(x[k]))return {error:k};}
  if(m==='q')x.q=x.m*x.l;else if(m==='m')x.m=x.q/x.l;else x.l=x.q/x.m;
  for(j=0;j<3;j++){k=todas[j];if(!isFinite(x[k])||x[k]<=0)return {error:'rango'};}
  x.resultado=x[m];x.julios=x.q*1000;
  return x;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
