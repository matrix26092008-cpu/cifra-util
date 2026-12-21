/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/resolver_triangulo.py. Ángulos en grados. */
var MODOS_TR=['lados','lal','ala','lla','rect_hip','rect_cat','rect_catetos'];
function numTr(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&v>=lo&&v<=hi)?v:NaN;
}
function ladoTr(x){return numTr(x,1e-6,1e9);}
function angTr(x){return numTr(x,1e-6,180-1e-6);}
function senTr(g){return Math.sin(g*Math.PI/180);}
function cosTr(g){return Math.cos(g*Math.PI/180);}
function gradTr(r){return r*180/Math.PI;}
function solTr(a,b,c,A,B,C){return {a:a,b:b,c:c,A:A,B:B,C:C,area:0.5*a*b*senTr(C),perimetro:a+b+c};}
function detalle(e){
  var m=e.modo,a,b,c,A,B,C,s,s2=null;
  if(MODOS_TR.indexOf(m)<0)return {error:'modo'};
  if(m==='lados'){
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    b=ladoTr(e.b);if(isNaN(b))return {error:'b'};
    c=ladoTr(e.c);if(isNaN(c))return {error:'c'};
    var l=[a,b,c].sort(function(x,y){return x-y;});
    if(l[2]>=(l[0]+l[1])*(1-1e-12))return {error:'desigualdad'};
    var ang=function(o,u,v){return gradTr(Math.acos(Math.max(-1,Math.min(1,(u*u+v*v-o*o)/(2*u*v)))));};
    s=solTr(a,b,c,ang(a,b,c),ang(b,a,c),ang(c,a,b));
  }else if(m==='lal'){
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    b=ladoTr(e.b);if(isNaN(b))return {error:'b'};
    C=angTr(e.C);if(isNaN(C))return {error:'C'};
    c=Math.sqrt(Math.max(0,a*a+b*b-2*a*b*cosTr(C)));
    if(!(c>0))return {error:'desigualdad'};
    s=solTr(a,b,c,gradTr(Math.atan2(a*senTr(C),b-a*cosTr(C))),gradTr(Math.atan2(b*senTr(C),a-b*cosTr(C))),C);
  }else if(m==='ala'){
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    A=angTr(e.A);if(isNaN(A))return {error:'A'};
    B=angTr(e.B);if(isNaN(B))return {error:'B'};
    if(A+B>=180-1e-9)return {error:'angulos'};
    C=180-A-B;
    s=solTr(a,a*senTr(B)/senTr(A),a*senTr(C)/senTr(A),A,B,C);
  }else if(m==='lla'){
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    b=ladoTr(e.b);if(isNaN(b))return {error:'b'};
    A=angTr(e.A);if(isNaN(A))return {error:'A'};
    var k=b*senTr(A)/a,posibles,sols=[];
    if(k>1+1e-9)return {error:'sin_solucion'};
    if(k>=1-1e-9)posibles=[90];
    else{var B1=gradTr(Math.asin(k));posibles=[B1,180-B1];}
    posibles.forEach(function(Bx){if(A+Bx<180-1e-9){var Cx=180-A-Bx;sols.push(solTr(a,b,a*senTr(Cx)/senTr(A),A,Bx,Cx));}});
    if(!sols.length)return {error:'sin_solucion'};
    s=sols[0];if(sols.length>1)s2=sols[1];
  }else if(m==='rect_hip'){
    c=ladoTr(e.c);if(isNaN(c))return {error:'c'};
    A=angTr(e.A);if(isNaN(A))return {error:'A'};
    if(A>=90)return {error:'agudo'};
    s=solTr(c*senTr(A),c*cosTr(A),c,A,90-A,90);
  }else if(m==='rect_cat'){
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    A=angTr(e.A);if(isNaN(A))return {error:'A'};
    if(A>=90)return {error:'agudo'};
    s=solTr(a,a*cosTr(A)/senTr(A),a/senTr(A),A,90-A,90);
  }else{
    a=ladoTr(e.a);if(isNaN(a))return {error:'a'};
    b=ladoTr(e.b);if(isNaN(b))return {error:'b'};
    s=solTr(a,b,Math.sqrt(a*a+b*b),gradTr(Math.atan2(a,b)),gradTr(Math.atan2(b,a)),90);
  }
  s.resultado=s.area;s.n_soluciones=s2?2:1;
  ['c','B','C','area','perimetro'].forEach(function(k){s[k+'2']=s2?s2[k]:null;});
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.area;}
