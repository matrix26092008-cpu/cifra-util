/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ley_ohm.py. */
function numOhm(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e9?n:NaN;
}
function detalle(e){
  var m=e.modo;if(['vi','vr','ir','vp','ip','rp'].indexOf(m)<0)return {error:'modo'};
  var x={},j,k;
  for(j=0;j<2;j++){k=m.charAt(j);x[k]=numOhm(e[k]);if(isNaN(x[k]))return {error:k};}
  var V=x.v,I=x.i,R=x.r,P=x.p;
  if(m==='vi'){R=V/I;P=V*I;}
  else if(m==='vr'){I=V/R;P=V*I;}
  else if(m==='ir'){V=I*R;P=V*I;}
  else if(m==='vp'){I=P/V;R=V/I;}
  else if(m==='ip'){V=P/I;R=V/I;}
  else{I=Math.sqrt(P/R);V=I*R;}
  var s={v:V,i:I,r:R,p:P},orden=['v','i','r','p'];
  for(j=0;j<4;j++)if(m.indexOf(orden[j])<0){s.resultado=s[orden[j]];break;}
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
