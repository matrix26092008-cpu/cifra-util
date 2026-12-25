/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ley_hooke.py. */
function numHk(x,max,positivo){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=max&&(!positivo||v>0)?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['f','k','x'].indexOf(modo)<0)return {error:'modo'};
  var f,k,x;
  if(modo==='f'){
    k=numHk(e.k,1e9,true);if(isNaN(k))return {error:'k'};
    x=numHk(e.x,1e6,false);if(isNaN(x))return {error:'x'};
    f=k*x;
  }else if(modo==='k'){
    f=numHk(e.f,1e15,false);if(isNaN(f))return {error:'f'};
    x=numHk(e.x,1e6,false);if(isNaN(x))return {error:'x'};
    if(x===0||!(f/x>0))return {error:'signo'};
    k=f/x;
  }else{
    f=numHk(e.f,1e15,false);if(isNaN(f))return {error:'f'};
    k=numHk(e.k,1e9,true);if(isNaN(k))return {error:'k'};
    x=f/k;
  }
  return {resultado:{f:f,k:k,x:x}[modo],fuerza:f,constante:k,x:x,energia:0.5*k*x*x};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
