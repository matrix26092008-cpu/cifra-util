/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/efecto_doppler.py. */
var SIGNO={a:1,x:-1,r:0};
function numDo(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);if(!isFinite(v)||v<0||v>1e12)return NaN;return v;
}
function detalle(e){
  var f=numDo(e.f);if(!(f>0))return {error:'f'};
  var v=numDo(e.v);if(!(v>0))return {error:'v'};
  var mf=e.mf===undefined?'r':e.mf,mo=e.mo===undefined?'r':e.mo;
  if(!SIGNO.hasOwnProperty(mf))return {error:'mf'};
  if(!SIGNO.hasOwnProperty(mo))return {error:'mo'};
  var a=0,b=0;
  if(mf!=='r'){a=numDo(e.vf===undefined?0:e.vf);if(isNaN(a))return {error:'vf'};}
  if(mo!=='r'){b=numDo(e.vo===undefined?0:e.vo);if(isNaN(b))return {error:'vo'};}
  var uf=SIGNO[mf]*a,uo=SIGNO[mo]*b;
  if(Math.abs(uf)>=v)return {error:'vf'};
  if(Math.abs(uo)>=v)return {error:'vo'};
  var fo=f*(v+uo)/(v-uf);
  return {fo:fo,df:fo-f,razon:fo/f,lam0:v/f,lam:(v-uf)/f,resultado:fo};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
