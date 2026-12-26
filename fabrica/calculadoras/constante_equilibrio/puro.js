/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/constante_equilibrio.py. */
function numKc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)?n:NaN;
}
function detalle(e){
  var m=e.modo,ids=['a','b','c','d'],coef={},num=1,den=1,prod=true,i,n,v;
  if(m!=='kc'&&m!=='q')return {error:'modo'};
  for(i=0;i<4;i++){n=ids[i];v=numKc(e[n]);if(isNaN(v)||v!==Math.floor(v)||v<((n==='a'||n==='c')?1:0)||v>10)return {error:n};coef[n]=v;}
  for(i=0;i<4;i++){
    n=ids[i];if(coef[n]===0)continue;
    v=numKc(e['c'+n]);
    if(isNaN(v)||v<0||v>1e6||(v===0&&(m==='kc'||i<2)))return {error:'c'+n};
    if(i<2)den*=Math.pow(v,coef[n]);else{num*=Math.pow(v,coef[n]);if(v===0)prod=false;}
  }
  if(den===0||!isFinite(num)||!isFinite(den))return {error:'rango'};
  var q=num/den,signo=0;
  if(!isFinite(q)||(q===0&&prod))return {error:'rango'};
  if(m==='q'){
    var k=numKc(e.k);if(isNaN(k)||k<=0)return {error:'k'};
    signo=Math.abs(q-k)<=1e-9*k?0:(q<k?1:-1);
  }
  return {resultado:q,cociente:q,numerador:num,denominador:den,delta_n:coef.c+coef.d-coef.a-coef.b,sentido:signo};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
