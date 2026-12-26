/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tasa_variacion_media.py. */
function coefsTvm(texto){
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
function hornerTvm(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s;}
function puntoTvm(x){
  if(x===undefined||x===null||x===''||typeof x==='boolean')return null;
  x=Number(x);return isFinite(x)&&Math.abs(x)<=1e4?x:null;
}
function detalle(e){
  var c=coefsTvm(e.p);if(!c)return {error:'p'};
  var x1=puntoTvm(e.x1);if(x1===null)return {error:'x1'};
  var x2=puntoTvm(e.x2);if(x2===null)return {error:'x2'};
  var dx=x2-x1;if(Math.abs(dx)<1e-6)return {error:'x2'};
  var f1=hornerTvm(c,x1),f2=hornerTvm(c,x2),dy=f2-f1,m=dy/dx+0;
  return {tasa:m,f1:f1,f2:f2,dx:dx,dy:dy,ordenada:f1-m*x1+0,coeficientes:c};
}
function calcular(e){var d=detalle(e);return d.error?null:d.tasa;}
