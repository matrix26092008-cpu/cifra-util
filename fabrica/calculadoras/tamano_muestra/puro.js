/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tamano_muestra.py. */
function numTm(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e12?v:NaN;
}
/* erfc: serie para t < 2,5 y fracción continua para la cola */
function erfcTm(t){
  if(t<0)return 2-erfcTm(-t);
  var i;
  if(t<2.5){
    var term=t,suma=t;
    for(i=1;i<200;i++){term*=2*t*t/(2*i+1);suma+=term;if(term<1e-18*suma)break;}
    return 1-2/Math.sqrt(Math.PI)*Math.exp(-t*t)*suma;
  }
  var f=t;
  for(i=80;i>=1;i--)f=t+(i/2)/f;
  return Math.exp(-t*t)/(Math.sqrt(Math.PI)*f);
}
/* z con P(Z > z) = cola, por bisección */
function zTm(cola){
  var a=0,b=10,i,m;
  for(i=0;i<80;i++){m=(a+b)/2;if(0.5*erfcTm(m/Math.SQRT2)>cola)a=m;else b=m;}
  return (a+b)/2;
}
function detalle(e){
  var tipo=e.tipo===undefined?'proporcion':e.tipo;
  if(tipo!=='proporcion'&&tipo!=='media')return {error:'tipo'};
  var c=numTm(e.confianza===undefined?95:e.confianza);if(isNaN(c)||c<50||c>99.99)return {error:'confianza'};
  var z=zTm((100-c)/200),n0,m;
  if(tipo==='proporcion'){
    var p=numTm(e.p);if(isNaN(p)||p<=0||p>=100)return {error:'p'};
    m=numTm(e.ep);if(isNaN(m)||m<=0||m>=100)return {error:'ep'};
    n0=z*z*(p/100)*(1-p/100)/Math.pow(m/100,2);
  }else{
    var s=numTm(e.sigma);if(isNaN(s)||s<=0)return {error:'sigma'};
    m=numTm(e.em);if(isNaN(m)||m<=0)return {error:'em'};
    n0=Math.pow(z*s/m,2);
  }
  if(!(n0<=1e12))return {error:tipo==='proporcion'?'ep':'em'};
  var exacto=n0;
  if(e.N!==undefined&&e.N!==null&&e.N!==''){
    var N=numTm(e.N);if(isNaN(N)||N!==Math.floor(N)||N<1)return {error:'N'};
    exacto=n0/(1+(n0-1)/N);
  }
  var n=Math.max(1,Math.ceil(exacto-1e-9));
  return {resultado:n,n:n,n_infinita:Math.max(1,Math.ceil(n0-1e-9)),n0:n0,exacto:exacto,z:z};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
