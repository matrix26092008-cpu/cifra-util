/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/distribucion_normal.py. */
function numNor(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e9?v:NaN;
}
/* erfc: serie para |t| < 2,5 y fracción continua para las colas */
function erfcNor(t){
  if(t<0)return 2-erfcNor(-t);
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
function phiNor(z){return 0.5*erfcNor(-z/Math.SQRT2);}
function detalle(e){
  var mu=numNor(e.mu);if(isNaN(mu))return {error:'mu'};
  var s=numNor(e.sigma);if(isNaN(s)||s<=0)return {error:'sigma'};
  var x=numNor(e.x);if(isNaN(x))return {error:'x'};
  var a=numNor(e.a);if(isNaN(a))return {error:'a'};
  var b=numNor(e.b);if(isNaN(b)||b<a)return {error:'b'};
  var z=(x-mu)/s,za=(a-mu)/s,zb=(b-mu)/s;
  var entre=za>0?phiNor(-za)-phiNor(-zb):phiNor(zb)-phiNor(za);
  return {resultado:phiNor(z),menor:phiNor(z),mayor:phiNor(-z),z:z,za:za,zb:zb,entre:Math.max(0,entre)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
