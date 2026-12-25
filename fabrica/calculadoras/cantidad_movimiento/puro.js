/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/cantidad_movimiento.py. */
function numCm(x,max,positivo){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=max&&(!positivo||v>0)?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['p','m','v','j','f'].indexOf(modo)<0)return {error:'modo'};
  var p=null,m=null,v=null,f=null,t=null,j=null;
  if(modo==='p'){
    m=numCm(e.m,1e9,true);if(isNaN(m))return {error:'m'};
    v=numCm(e.v,1e9,false);if(isNaN(v))return {error:'v'};
    p=m*v;
  }else if(modo==='m'){
    p=numCm(e.p,1e18,false);if(isNaN(p))return {error:'p'};
    v=numCm(e.v,1e9,false);if(isNaN(v))return {error:'v'};
    if(v===0||!(p/v>0))return {error:'signo'};
    m=p/v;
  }else if(modo==='v'){
    p=numCm(e.p,1e18,false);if(isNaN(p))return {error:'p'};
    m=numCm(e.m,1e9,true);if(isNaN(m))return {error:'m'};
    v=p/m;
  }else if(modo==='j'){
    f=numCm(e.f,1e12,false);if(isNaN(f))return {error:'f'};
    t=numCm(e.t,1e9,true);if(isNaN(t))return {error:'t'};
    j=f*t;
  }else{
    j=numCm(e.d,1e18,false);if(isNaN(j))return {error:'d'};
    t=numCm(e.t,1e9,true);if(isNaN(t))return {error:'t'};
    f=j/t;
  }
  return {resultado:{p:p,m:m,v:v,j:j,f:f}[modo],momento:p,masa:m,velocidad:v,fuerza:f,tiempo:t,impulso:j};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
