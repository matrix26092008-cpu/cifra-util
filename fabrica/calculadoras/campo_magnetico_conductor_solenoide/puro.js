/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/campo_magnetico_conductor_solenoide.py. */
var MU0=1.25663706127e-6;
function numCM(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);if(!isFinite(v)||v<=0||v>1e9)return NaN;return v;
}
function detalle(e){
  var modo=e.modo===undefined?'h':e.modo;
  if(modo!=='h'&&modo!=='e'&&modo!=='s')return {error:'modo'};
  var i=numCM(e.i);if(isNaN(i))return {error:'i'};
  var b,n=null,N;
  if(modo==='h'){
    var d=numCM(e.d);if(isNaN(d))return {error:'d'};
    b=MU0*i/(2*Math.PI*(d/100));
  }else{
    N=numCM(e.espiras);if(isNaN(N)||N!==Math.floor(N))return {error:'espiras'};
    if(modo==='e'){
      var R=numCM(e.radio);if(isNaN(R))return {error:'radio'};
      b=MU0*N*i/(2*(R/100));
    }else{
      var L=numCM(e.largo);if(isNaN(L))return {error:'largo'};
      var mur=numCM(e.mur===undefined?1:e.mur);if(isNaN(mur))return {error:'mur'};
      n=N/(L/100);
      b=MU0*mur*N*i/(L/100);
    }
  }
  var r={B_uT:b*1e6,B_mT:b*1e3,B_T:b,resultado:b*1e6};
  if(n!==null)r.n=n;
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
