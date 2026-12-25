/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/trabajo_potencia_mecanica.py. */
function numTp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)?n:NaN;
}
function detalle(e){
  var x={},ids=['f','d','t'],j,k,v;
  for(j=0;j<3;j++){k=ids[j];v=numTp(e[k]);if(!(v>0&&v<=1e9))return {error:k};x[k]=v;}
  var a=(e.ang===undefined||e.ang===null||e.ang==='')?0:numTp(e.ang);
  if(!(a>=0&&a<=180))return {error:'ang'};
  var c=a===90?0:Math.cos(a*Math.PI/180),w=x.f*x.d*c;
  return {w:w,p:w/x.t,fu:x.f*c,f:x.f,d:x.d,t:x.t,ang:a};
}
function calcular(e){var d=detalle(e);return d.error?null:d.w;}
