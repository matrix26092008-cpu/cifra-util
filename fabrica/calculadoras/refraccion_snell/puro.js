/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/refraccion_snell.py. */
function numSnell(x,mn,mx){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=mn&&n<=mx?n:NaN;
}
function detalle(e){
  var a=numSnell(e.n1,1,10),b=numSnell(e.n2,1,10),t=numSnell(e.ang,0,90);
  if(isNaN(a))return {error:'n1'};
  if(isNaN(b))return {error:'n2'};
  if(isNaN(t))return {error:'ang'};
  var s=a*Math.sin(t*Math.PI/180)/b,total=s>1+1e-12?1:0;
  var theta2=total?null:Math.asin(Math.min(s,1))*180/Math.PI;
  var critico=a>b?Math.asin(b/a)*180/Math.PI:null;
  return {resultado:total?t:theta2,theta2:theta2,total:total,critico:critico,desviacion:total?null:theta2-t,n1:a,n2:b,ang:t};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
