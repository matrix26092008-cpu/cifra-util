/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/sistema_ecuaciones_2x2.py. */
function numSi(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e9)?v:NaN;
}
function restaSi(p,q){var d=p-q;return Math.abs(d)<=1e-12*(Math.abs(p)+Math.abs(q))?0:d;}
function detalle(e){
  var v={},i,k,l,tipo,x=null,y=null;
  if(e.modo!=='sistema'&&e.modo!=='ecuacion')return {error:'modo'};
  l=e.modo==='ecuacion'?['a','b','c']:['a1','b1','c1','a2','b2','c2'];
  for(i=0;i<l.length;i++){k=l[i];v[k]=numSi(e[k]);if(isNaN(v[k]))return {error:k};}
  if(e.modo==='ecuacion'){
    var n=restaSi(v.c,v.b);
    if(v.a!==0){tipo='unica';x=n/v.a+0;}else tipo=n===0?'infinitas':'sin_solucion';
    return {resultado:v.a,tipo:tipo,x:x,y:null,det:v.a,det_x:n,det_y:null};
  }
  var det=restaSi(v.a1*v.b2,v.a2*v.b1),dx=restaSi(v.c1*v.b2,v.c2*v.b1),dy=restaSi(v.a1*v.c2,v.a2*v.c1);
  var z1=v.a1===0&&v.b1===0,z2=v.a2===0&&v.b2===0;
  if(det!==0){tipo='unica';x=dx/det+0;y=dy/det+0;}
  else if((z1&&v.c1!==0)||(z2&&v.c2!==0))tipo='sin_solucion';
  else if(z1||z2)tipo='infinitas';
  else tipo=(dx===0&&dy===0)?'infinitas':'sin_solucion';
  return {resultado:det,tipo:tipo,x:x,y:y,det:det,det_x:dx,det_y:dy};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
