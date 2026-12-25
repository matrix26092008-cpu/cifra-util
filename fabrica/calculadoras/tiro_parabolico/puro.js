/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tiro_parabolico.py. */
function numTi(x,min,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=min&&n<=max?n:NaN;
}
function detalle(e){
  var v0=numTi(e.v0,0,1e6);if(isNaN(v0))return {error:'v0'};
  var ang=numTi(e.ang,-90,90);if(isNaN(ang))return {error:'ang'};
  var h=numTi(e.h,0,1e9);if(isNaN(h))return {error:'h'};
  var g=numTi(e.g,1e-6,1e6);if(isNaN(g))return {error:'g'};
  var rad=ang*Math.PI/180,vx=Math.abs(ang)===90?0:v0*Math.cos(rad),vy=v0*Math.sin(rad);
  var raiz=Math.sqrt(vy*vy+2*g*h);
  var t=vy>=0?(vy+raiz)/g:2*h/(raiz-vy);
  var ts=vy>0?vy/g:0,H=h+(vy>0?vy*vy/(2*g):0);
  return {resultado:vx*t,R:vx*t,t:t,H:H,ts:ts,vf:Math.sqrt(vx*vx+raiz*raiz),vx:vx,vy:vy};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
