/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_segundo_grado.py */
function numEc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1000000?v:NaN;
}
function detalle(e){
  var a=numEc(e.a);if(isNaN(a)||a===0)return {error:'a'};
  var b=numEc(e.b);if(isNaN(b))return {error:'b'};
  var c=numEc(e.c);if(isNaN(c))return {error:'c'};
  var D=b*b-4*a*c,xv=-b/(2*a),yv=c-b*b/(4*a),x1=null,x2=null,n,im=0;
  if(D>=0){var r=Math.sqrt(D),p=(-b-r)/(2*a),q=(-b+r)/(2*a);x1=Math.min(p,q);x2=Math.max(p,q);n=D===0?1:2;}
  else{n=0;im=Math.sqrt(-D)/(2*Math.abs(a));}
  return {discriminante:D,n_soluciones:n,x1:x1,x2:x2,parte_real:xv,parte_imaginaria:im,vertice_x:xv,vertice_y:yv};
}
function calcular(e){var d=detalle(e);return d.error?null:d.discriminante;}
