/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/transformador_electrico.py. */
function numTr(x,min,max,entero){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);if(!isFinite(n)||n>max||(min===null?n<=0:n<min)||(entero&&n!==Math.floor(n)))return NaN;return n;
}
function detalle(e){
  var m=e.modo;if(m!=='vs'&&m!=='ns')return {error:'modo'};
  var vp=numTr(e.vp,null,1e9);if(isNaN(vp))return {error:'vp'};
  var np=numTr(e.np,1,1e7,true);if(isNaN(np))return {error:'np'};
  var ns,vs;
  if(m==='vs'){ns=numTr(e.ns,1,1e7,true);if(isNaN(ns))return {error:'ns'};vs=vp*ns/np;}
  else{vs=numTr(e.vs,null,1e9);if(isNaN(vs))return {error:'vs'};ns=np*vs/vp;}
  var is=numTr(e.isec,0,1e9);if(isNaN(is))return {error:'isec'};
  var tipo=Math.abs(ns-np)<=1e-12*Math.max(ns,np)?0:(ns>np?1:-1);
  var s={vp:vp,vs:vs,np:np,ns:ns,ip:is*ns/np,isec:is,p:vs*is,relacion:np/ns,m:ns/np,tipo:tipo};
  s.resultado=s[m];return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
