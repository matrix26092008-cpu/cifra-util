/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/vectores.py. */
function numVe(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e6)?v:NaN;
}
function detalle(e){
  var dim=String(e.dim===undefined?2:e.dim);
  if(dim!=='2'&&dim!=='3')return {error:'dim'};
  var c=dim==='3'?['a1','a2','a3','b1','b2','b3']:['a1','a2','b1','b2'],v={a3:0,b3:0},i;
  for(i=0;i<c.length;i++){v[c[i]]=numVe(e[c[i]]);if(isNaN(v[c[i]]))return {error:c[i]};}
  var s1=v.a1+v.b1+0,s2=v.a2+v.b2+0,s3=v.a3+v.b3+0;
  var ma=Math.sqrt(v.a1*v.a1+v.a2*v.a2+v.a3*v.a3),mb=Math.sqrt(v.b1*v.b1+v.b2*v.b2+v.b3*v.b3),ms=Math.sqrt(s1*s1+s2*s2+s3*s3);
  var esc=v.a1*v.b1+v.a2*v.b2+v.a3*v.b3+0,ang=null;
  if(ma>0&&mb>0){
    var c1=v.a2*v.b3-v.a3*v.b2,c2=v.a3*v.b1-v.a1*v.b3,c3=v.a1*v.b2-v.a2*v.b1;
    ang=Math.atan2(Math.sqrt(c1*c1+c2*c2+c3*c3),esc)*180/Math.PI;
  }
  return {resultado:esc,escalar:esc,s1:s1,s2:s2,s3:s3,modulo_a:ma,modulo_b:mb,modulo_suma:ms,angulo:ang};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
