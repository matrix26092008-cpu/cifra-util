/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/teorema_pitagoras.py */
function numTp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e9?v:NaN;
}
function detalle(e){
  if(e.buscar!=='hipotenusa'&&e.buscar!=='cateto')return {error:'buscar'};
  var a=numTp(e.a);if(isNaN(a))return {error:'a'};
  var b=numTp(e.b);if(isNaN(b))return {error:'b'};
  var c1=a,c2,hip,lado;
  if(e.buscar==='hipotenusa'){c2=b;hip=Math.sqrt(a*a+b*b);lado=hip;}
  else{if(!(b>a))return {error:'b'};hip=b;c2=Math.sqrt(b*b-a*a);lado=c2;}
  return {lado:lado,cateto_a:c1,cateto_b:c2,hipotenusa:hip,area:c1*c2/2,perimetro:c1+c2+hip};
}
function calcular(e){var d=detalle(e);return d.error?null:d.lado;}
