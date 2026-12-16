/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/volumen_figuras.py */
function numVf(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e6?v:NaN;
}
function detalle(e){
  var f=e.figura;
  if(f!=='cubo'&&f!=='prisma'&&f!=='cilindro'&&f!=='esfera'&&f!=='cono')return {error:'figura'};
  var a=numVf(e.a);if(isNaN(a))return {error:'a'};
  if(f==='cubo')return {volumen:a*a*a,superficie:6*a*a};
  if(f==='esfera')return {volumen:4/3*Math.PI*a*a*a,superficie:4*Math.PI*a*a};
  var b=numVf(e.b);if(isNaN(b))return {error:'b'};
  if(f==='cilindro')return {volumen:Math.PI*a*a*b,superficie:2*Math.PI*a*(a+b)};
  if(f==='cono'){var g=Math.sqrt(a*a+b*b);return {volumen:Math.PI*a*a*b/3,superficie:Math.PI*a*(a+g),generatriz:g};}
  var c=numVf(e.c);if(isNaN(c))return {error:'c'};
  return {volumen:a*b*c,superficie:2*(a*b+b*c+a*c)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.volumen;}
