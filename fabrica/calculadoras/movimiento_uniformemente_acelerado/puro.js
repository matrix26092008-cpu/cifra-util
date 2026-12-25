/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/movimiento_uniformemente_acelerado.py. */
function numMu(x,max,min){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&Math.abs(n)<=max&&(min===undefined||n>=min)?n:NaN;
}
function primerT(v0,a,s){
  if(s===0)return 0;
  if(a===0)return v0===0||s/v0<0?NaN:s/v0;
  var disc=v0*v0+2*a*s;if(disc<-1e-9*v0*v0)return NaN;
  var r=Math.sqrt(Math.max(disc,0)),q=-(v0+(v0>=0?r:-r)),raices=[q/a];
  if(q!==0)raices.push(-2*s/q);
  var buenas=raices.filter(function(x){return x>=0;});
  return buenas.length?Math.min.apply(null,buenas):NaN;
}
function detalle(e){
  var modo=e.modo;if(['vs','a','t','ts'].indexOf(modo)<0)return {error:'modo'};
  var v0=numMu(e.v0,1e9),v,a,t,s,res;if(isNaN(v0))return {error:'v0'};
  if(modo==='vs'){
    a=numMu(e.a,1e9);if(isNaN(a))return {error:'a'};
    t=numMu(e.t,1e9,0);if(isNaN(t))return {error:'t'};
    v=v0+a*t;s=v0*t+0.5*a*t*t;res=v;
  }else if(modo==='a'){
    v=numMu(e.v,1e9);if(isNaN(v))return {error:'v'};
    t=numMu(e.t,1e9,0);if(isNaN(t)||t===0)return {error:'t'};
    a=(v-v0)/t;s=v0*t+0.5*a*t*t;res=a;
  }else if(modo==='t'){
    v=numMu(e.v,1e9);if(isNaN(v))return {error:'v'};
    a=numMu(e.a,1e9);if(isNaN(a))return {error:'a'};
    if(a===0||(v-v0)/a<0)return {error:'sin_t'};
    t=Math.abs((v-v0)/a);s=v0*t+0.5*a*t*t;res=t;
  }else{
    a=numMu(e.a,1e9);if(isNaN(a))return {error:'a'};
    s=numMu(e.s,1e18);if(isNaN(s))return {error:'s'};
    t=primerT(v0,a,s);if(isNaN(t))return {error:'sin_s'};
    v=v0+a*t;res=t;
  }
  return {resultado:res,v0:v0,v:v,a:a,t:t,s:s};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
