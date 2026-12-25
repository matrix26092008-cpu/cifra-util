/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/resistencias_serie_paralelo.py. */
function numRes(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e9?n:NaN;
}
function detalle(e){
  if(e.conexion!=='serie'&&e.conexion!=='paralelo')return {error:'conexion'};
  var n=numRes(e.n);if(isNaN(n)||n!==Math.floor(n)||n<2||n>6)return {error:'n'};
  var serie=0,inv=0,j,r;
  for(j=1;j<=n;j++){r=numRes(e['r'+j]);if(isNaN(r))return {error:'r'+j};serie+=r;inv+=1/r;}
  if(!isFinite(inv))return {error:'r1'};
  var par=1/inv;
  return {resultado:e.conexion==='serie'?serie:par,serie:serie,paralelo:par,n:n};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
