/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/numeros_complejos.py. */
function numCx(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e9)?v+0:NaN;
}
function limpioCx(v,escala){return Math.abs(v)<=1e-12*escala?0:v+0;}
function detalle(e){
  var op=e.op===undefined?'forma':String(e.op);
  if(['forma','suma','resta','producto','cociente'].indexOf(op)<0)return {error:'op'};
  var a=numCx(e.a);if(isNaN(a))return {error:'a'};
  var b=numCx(e.b);if(isNaN(b))return {error:'b'};
  var c,d,x,y;
  if(op!=='forma'){
    c=numCx(e.c);if(isNaN(c))return {error:'c'};
    d=numCx(e.d);if(isNaN(d))return {error:'d'};
  }
  if(op==='forma'){x=a;y=b;}
  else if(op==='suma'||op==='resta'){
    var s=op==='suma'?1:-1;
    x=limpioCx(a+s*c,Math.abs(a)+Math.abs(c));y=limpioCx(b+s*d,Math.abs(b)+Math.abs(d));
  }else if(op==='producto'){
    x=limpioCx(a*c-b*d,Math.abs(a*c)+Math.abs(b*d));y=limpioCx(a*d+b*c,Math.abs(a*d)+Math.abs(b*c));
  }else{
    var den=c*c+d*d;if(den<1e-18)return {error:'cero'};
    x=limpioCx(a*c+b*d,Math.abs(a*c)+Math.abs(b*d))/den+0;y=limpioCx(b*c-a*d,Math.abs(b*c)+Math.abs(a*d))/den+0;
  }
  var mod=Math.hypot(x,y),rad=mod===0?null:Math.atan2(y,x);
  return {re:x,im:y,modulo:mod,arg_grados:rad===null?null:rad*180/Math.PI,arg_rad:rad};
}
function calcular(e){var d=detalle(e);return d.error?null:d.modulo;}
