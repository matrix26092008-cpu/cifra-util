/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/derivada_polinomio.py. */
function coefsPol(texto){
  if(typeof texto!=='string')return null;
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),c=[],i;
  if(!tr.length||tr.length>7)return null;
  for(i=0;i<tr.length;i++){
    var t=tr[i].replace(',','.');
    if(!/^[+-]?(\d+(\.\d*)?|\.\d+)$/.test(t))return null;
    var v=Number(t);
    if(v!==0&&!(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))return null;
    c.push(v+0);
  }
  while(c.length>1&&c[0]===0)c=c.slice(1);
  return c;
}
function hornerPol(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s;}
function detalle(e){
  var c=coefsPol(e.p);if(!c)return {error:'p'};
  var x=e.x===undefined?0:e.x;
  if(x===''||x===null||typeof x==='boolean')return {error:'x'};
  x=Number(x);if(!(isFinite(x)&&Math.abs(x)<=1e4))return {error:'x'};
  var g=c.length-1,d=c.slice(0,-1).map(function(v,i){return v*(g-i);});
  if(!d.length)d=[0];
  var valor=hornerPol(c,x),m=hornerPol(d,x);
  var sal={pendiente:m,valor:valor,ordenada:valor-m*x+0,coeficientes:c,derivada:d};
  for(var k=0;k<6;k++)sal['d'+k]=k<d.length?d[d.length-1-k]:0;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.pendiente;}
