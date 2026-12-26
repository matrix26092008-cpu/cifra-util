/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/posicion_relativa_rectas.py. */
function numRR(v){
  if(v===undefined||v===null||v===''||typeof v==='boolean')return null;
  var x=Number(v);
  if(!isFinite(x)||(x!==0&&!(Math.abs(x)>=1e-6&&Math.abs(x)<=1e6)))return null;
  return x+0;
}
function restaRR(p,q){var d=p-q;return Math.abs(d)<=1e-12*(Math.abs(p)+Math.abs(q))?0:d;}
function detalle(e){
  var k=['a1','b1','c1','a2','b2','c2'],d={},i;
  for(i=0;i<k.length;i++){d[k[i]]=numRR(e[k[i]]);if(d[k[i]]===null)return {error:k[i]};}
  var a1=d.a1,b1=d.b1,c1=d.c1,a2=d.a2,b2=d.b2,c2=d.c2;
  if(a1===0&&b1===0)return {error:'recta1'};
  if(a2===0&&b2===0)return {error:'recta2'};
  var det=restaRR(a1*b2,a2*b1),r={angulo:0,posicion:1,det:det,x:null,y:null};
  if(det!==0){
    r.x=restaRR(b1*c2,b2*c1)/det+0;
    r.y=restaRR(a2*c1,a1*c2)/det+0;
    r.angulo=Math.atan2(Math.abs(det),Math.abs(restaRR(a1*a2,-b1*b2)))*180/Math.PI;
  }else{
    r.posicion=(restaRR(a1*c2,a2*c1)===0&&restaRR(b1*c2,b2*c1)===0)?2:0;
  }
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.angulo;}
