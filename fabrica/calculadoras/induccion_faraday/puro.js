/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/induccion_faraday.py. */
var UB_FAR={t:1,mt:1e-3},UA_FAR={m2:1,cm2:1e-4},UF_FAR={wb:1,mwb:1e-3},UT_FAR={s:1,ms:1e-3};
function numFar(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&Math.abs(n)<=1e9?n:NaN;
}
function conFar(x,u,def,tabla){u=u===undefined?def:u;return tabla.hasOwnProperty(u)?numFar(x)*tabla[u]:NaN;}
function detalle(e){
  var modo=e.modo===undefined?'b':e.modo;
  if(modo!=='b'&&modo!=='a'&&modo!=='f')return {error:'modo'};
  var n=numFar(e.n);
  if(isNaN(n)||n<1||n!==Math.floor(n))return {error:'n'};
  var t=conFar(e.dt,e.udt,'s',UT_FAR);
  if(!(t>=1e-12))return {error:'dt'};
  var p1,p2;
  if(modo==='f'){
    p1=conFar(e.f1,e.uf1,'mwb',UF_FAR);if(isNaN(p1))return {error:'f1'};
    p2=conFar(e.f2,e.uf2,'mwb',UF_FAR);if(isNaN(p2))return {error:'f2'};
  }else{
    var g=numFar(e.ang===undefined?0:e.ang);
    if(!(g>=0&&g<=180))return {error:'ang'};
    var c=Math.cos(g*Math.PI/180);if(Math.abs(c)<1e-12)c=0;
    if(modo==='b'){
      var x1=conFar(e.b1,e.ub1,'t',UB_FAR);if(isNaN(x1))return {error:'b1'};
      var x2=conFar(e.b2,e.ub2,'t',UB_FAR);if(isNaN(x2))return {error:'b2'};
      var s=conFar(e.a,e.uaf,'cm2',UA_FAR);if(!(s>=0))return {error:'a'};
      p1=x1*s*c;p2=x2*s*c;
    }else{
      var x=conFar(e.b,e.ubf,'t',UB_FAR);if(isNaN(x))return {error:'b'};
      var s1=conFar(e.a1,e.ua1,'cm2',UA_FAR);if(!(s1>=0))return {error:'a1'};
      var s2=conFar(e.a2,e.ua2,'cm2',UA_FAR);if(!(s2>=0))return {error:'a2'};
      p1=x*s1*c;p2=x*s2*c;
    }
  }
  var d=p2-p1,fem=-n*d/t;
  return {resultado:fem+0,modulo_fem:Math.abs(fem),phi1:p1+0,phi2:p2+0,dphi:d+0,ndphi:n*d+0,dt_s:t};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
