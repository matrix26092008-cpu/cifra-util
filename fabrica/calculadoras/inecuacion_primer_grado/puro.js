/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/inecuacion_primer_grado.py */
function numIn(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return isFinite(v)&&(v===0||(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))?v:null;
}
function resta(p,q){var r=p-q;return Math.abs(r)<=1e-12*Math.max(Math.abs(p),Math.abs(q))?0:r+0;}
function detalle(e){
  var a=numIn(e.a);if(a===null)return {error:'a'};
  var b=numIn(e.b);if(b===null)return {error:'b'};
  var c=numIn(e.c);if(c===null)return {error:'c'};
  var d=numIn(e.d);if(d===null)return {error:'d'};
  var signo=e.signo===undefined?'lt':e.signo;
  if(['lt','le','gt','ge'].indexOf(signo)<0)return {error:'signo'};
  var A=resta(a,c),B=resta(d,b),x1=null,invierte=false,fin=signo,iv,forma;
  if(A===0){
    var cierto={lt:0<B,le:0<=B,gt:0>B,ge:0>=B}[signo];
    iv=cierto?[[null,null,false,false]]:[];forma=cierto?'reales':'vacio';
  }else{
    x1=B/A+0;invierte=A<0;
    if(invierte)fin={lt:'gt',le:'ge',gt:'lt',ge:'le'}[signo];
    var igual=fin==='le'||fin==='ge';
    iv=(fin==='gt'||fin==='ge')?[[x1,null,igual,false]]:[[null,x1,false,igual]];forma='semirrecta';
  }
  return {coef:A,termino:B,invierte:invierte,signo_final:fin,x1:x1,forma:forma,n_intervalos:iv.length,intervalos:iv};
}
function calcular(e){var d=detalle(e);return d.error?null:d.n_intervalos;}
