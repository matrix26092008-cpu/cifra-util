/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_radical.py */
function numIn(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return isFinite(v)&&(v===0||(Math.abs(v)>=0.001&&Math.abs(v)<=1000))?v+0:null;
}
function detalle(e){
  var a=numIn(e.a);if(a===null)return {error:'a'};
  var b=numIn(e.b);if(b===null)return {error:'b'};
  var c=numIn(e.c);if(c===null)return {error:'c'};
  var d=numIn(e.d);if(d===null)return {error:'d'};
  if(a===0&&c===0)return {error:'sin_x'};
  var A=c*c,B=2*c*d-a,C=d*d-b,disc=null,cand;
  if(c===0)cand=[-C/B+0];
  else{
    disc=a*a-4*a*c*d+4*b*c*c;
    if(Math.abs(disc)<=1e-12*(a*a+Math.abs(4*a*c*d)+Math.abs(4*b*c*c)))disc=0;
    if(disc<0)cand=[];
    else if(disc===0)cand=[-B/(2*A)+0];
    else{var q=-(B+(B<0?-1:1)*Math.sqrt(disc))/2;cand=[q/A+0,C/q+0].sort(function(u,v){return u-v;});}
  }
  var lista=cand.map(function(x){
    var g=c*x+d;
    if(Math.abs(g)<=1e-9*Math.max(Math.abs(c*x),Math.abs(d),1e-3))g=0;
    return {x:x,radicando:g>=0?Math.max(a*x+b,0):a*x+b,derecha:g,valida:g>=0};
  });
  var validas=lista.filter(function(p){return p.valida;}).map(function(p){return p.x;});
  var falsas=lista.filter(function(p){return !p.valida;}).map(function(p){return p.x;});
  return {A:A,B:B,C:C,discriminante:disc,candidatas:lista,n_candidatas:lista.length,n_soluciones:validas.length,n_falsas:falsas.length,
    x1:validas.length?validas[0]:null,x2:validas.length>1?validas[1]:null,falsa:falsas.length?falsas[0]:null};
}
function calcular(e){var d=detalle(e);return d.error?null:d.n_soluciones;}
