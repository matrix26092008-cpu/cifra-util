/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/segunda_ley_newton.py. */
function numNw(x,max,positivo){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=max&&(!positivo||v>0)?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['f','m','a','p','mp'].indexOf(modo)<0)return {error:'modo'};
  var g=numNw(e.g,1000,true);if(isNaN(g))return {error:'g'};
  var fuerza=null,acel=null,masa,f,m,a,p;
  if(modo==='f'){
    m=numNw(e.m,1e9,true);if(isNaN(m))return {error:'m'};
    a=numNw(e.a,1e9,false);if(isNaN(a))return {error:'a'};
    masa=m;acel=a;fuerza=m*a;
  }else if(modo==='a'){
    f=numNw(e.f,1e18,false);if(isNaN(f))return {error:'f'};
    m=numNw(e.m,1e9,true);if(isNaN(m))return {error:'m'};
    fuerza=f;masa=m;acel=f/m;
  }else if(modo==='m'){
    f=numNw(e.f,1e18,false);if(isNaN(f))return {error:'f'};
    a=numNw(e.a,1e9,false);if(isNaN(a))return {error:'a'};
    if(a===0||!(f/a>0))return {error:'signo'};
    fuerza=f;acel=a;masa=f/a;
  }else if(modo==='p'){
    masa=numNw(e.m,1e9,true);if(isNaN(masa))return {error:'m'};
  }else{
    p=numNw(e.p,1e12,true);if(isNaN(p))return {error:'p'};
    masa=p/g;
  }
  var peso=masa*g,res={f:fuerza,m:masa,a:acel,p:peso,mp:masa}[modo];
  return {resultado:res,fuerza:fuerza,masa:masa,aceleracion:acel,peso:peso};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
