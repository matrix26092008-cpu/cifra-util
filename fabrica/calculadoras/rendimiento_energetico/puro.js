/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/rendimiento_energetico.py. */
function numRe(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v:NaN;
}
function detalle(e){
  var modo=e.modo||'rendimiento',total,util,r;
  if(modo!=='rendimiento'&&modo!=='util'&&modo!=='total')return {error:'modo'};
  if(modo==='rendimiento'){
    total=numRe(e.total);if(!(total>0&&total<=1e18))return {error:'total'};
    util=numRe(e.util);if(!(util>=0&&util<=total))return {error:'util'};
    r=util/total*100;
  }else if(modo==='util'){
    total=numRe(e.total);if(!(total>0&&total<=1e18))return {error:'total'};
    r=numRe(e.r);if(!(r>=0&&r<=100))return {error:'r'};
    util=total*r/100;
  }else{
    util=numRe(e.util);if(!(util>0&&util<=1e18))return {error:'util'};
    r=numRe(e.r);if(!(r>0&&r<=100))return {error:'r'};
    total=util*100/r;if(total>1e18)return {error:'r'};
  }
  return {r:r,util:util,total:total,perdida:total-util,modo:modo};
}
function calcular(e){var d=detalle(e);return d.error?null:(d.modo==='rendimiento'?d.r:(d.modo==='util'?d.util:d.total));}
