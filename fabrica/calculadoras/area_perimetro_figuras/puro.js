/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/area_perimetro_figuras.py */
function numAp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e9?v:NaN;
}
function detalle(e){
  var f=e.figura;
  if(f!=='cuadrado'&&f!=='rectangulo'&&f!=='triangulo'&&f!=='circulo')return {error:'figura'};
  var a=numAp(e.a);if(isNaN(a))return {error:'a'};
  if(f==='cuadrado')return {area:a*a,perimetro:4*a};
  if(f==='circulo')return {area:Math.PI*a*a,perimetro:2*Math.PI*a,diametro:2*a};
  var b=numAp(e.b);if(isNaN(b))return {error:'b'};
  if(f==='rectangulo')return {area:a*b,perimetro:2*(a+b)};
  var c=numAp(e.c);if(isNaN(c))return {error:'c'};
  if(!(a+b>c&&a+c>b&&b+c>a))return {error:'c'};
  var s=(a+b+c)/2;
  return {area:Math.sqrt(s*(s-a)*(s-b)*(s-c)),perimetro:a+b+c};
}
function calcular(e){var d=detalle(e);return d.error?null:d.area;}
