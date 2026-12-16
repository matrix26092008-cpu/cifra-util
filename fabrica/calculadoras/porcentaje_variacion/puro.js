/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/porcentaje_variacion.py.
   INE, Manual básico de estadística, cap. 6: cambio porcentual = (A − B) / B · 100; proporción = parte / total · 100. */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(x);}
function en(x,mn,mx,estricto){return x===x&&(estricto?x>mn:x>=mn)&&x<=mx;}
function detalle(e){
  var L=1e12,m=e.modo,a,b,p,t,v;
  if(m==='variacion'){
    b=num(e.valor_inicial);a=num(e.valor_final);
    if(!en(b,0,L,true))return {error:'valor_inicial'};
    if(!en(a,0,L,false))return {error:'valor_final'};
    return {modo:m,resultado:(a-b)/b*100,diferencia:a-b,factor:a/b};
  }
  if(m==='proporcion'){
    p=num(e.parte);t=num(e.total);
    if(!en(p,0,L,false))return {error:'parte'};
    if(!en(t,0,L,true))return {error:'total'};
    return {modo:m,resultado:p/t*100,diferencia:t-p,factor:p/t};
  }
  if(m==='aplicar'){
    v=num(e.valor);p=num(e.porcentaje);
    if(!en(v,0,L,false))return {error:'valor'};
    if(!en(p,-100,1e6,false))return {error:'porcentaje'};
    return {modo:m,resultado:v*(1+p/100),diferencia:v*p/100,factor:1+p/100};
  }
  if(m==='parte'){
    t=num(e.total);p=num(e.porcentaje);
    if(!en(t,0,L,false))return {error:'total'};
    if(!en(p,-1e6,1e6,false))return {error:'porcentaje'};
    return {modo:m,resultado:t*p/100,diferencia:t-t*p/100,factor:p/100};
  }
  return {error:'modo'};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
