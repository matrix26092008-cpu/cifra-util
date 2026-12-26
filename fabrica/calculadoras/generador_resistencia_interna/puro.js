/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/generador_resistencia_interna.py. */
function numGen(x,cero){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=0&&n<=1e9&&(n>0||cero)?n:NaN;
}
function detalle(e){
  var m=e.modo;if(['rext','i','dos'].indexOf(m)<0)return {error:'modo'};
  var falta=null;
  function leer(k,cero){var x=numGen(e[k],cero!==false);if(isNaN(x)&&!falta)falta=k;return x;}
  if(m==='dos'){
    var a=leer('i1'),va=leer('v1'),b=leer('i2'),vb=leer('v2');
    if(falta)return {error:falta};
    if(a===b)return {error:'i2'};
    var rd=(va-vb)/(b-a);if(rd<0)return {error:'v2'};
    var ed=va+a*rd;if(!(ed>0))return {error:'v1'};
    return {fem:ed,r_int:rd,i:null,v:null,r_ext:null,p_gen:null,p_int:null,p_ext:null,i_cc:rd>0?ed/rd:null,resultado:rd};
  }
  var f=leer('fem',false),r=leer('r'),R,I,V;
  if(m==='rext'){
    R=leer('rext');if(falta)return {error:falta};
    if(R+r===0)return {error:'rext'};
    I=f/(R+r);V=I*R;
  }else{
    I=leer('i');if(falta)return {error:falta};
    V=f-I*r;if(V<-1e-9*f)return {error:'i'};
    V=Math.max(V,0);R=I>0?V/I:null;
  }
  return {fem:f,r_int:r,i:I,v:V,r_ext:R,p_gen:f*I,p_int:I*I*r,p_ext:V*I,i_cc:r>0?f/r:null,resultado:m==='rext'?I:V};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
