/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/intervalo_confianza.py. */
function numIc(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e9?v:NaN;
}
/* erfc: serie para t < 2,5 y fracción continua para la cola */
function erfcIc(t){
  if(t<0)return 2-erfcIc(-t);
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
function zIc(cola){
  var a=0,b=10,i,m;
  for(i=0;i<80;i++){m=(a+b)/2;if(0.5*erfcIc(m/Math.SQRT2)>cola)a=m;else b=m;}
  return (a+b)/2;
}
function detalle(e){
  var tipo=e.tipo===undefined?'media':e.tipo;
  if(tipo!=='media'&&tipo!=='proporcion')return {error:'tipo'};
  var c=numIc(e.confianza===undefined?95:e.confianza);if(isNaN(c)||c<50||c>99.99)return {error:'confianza'};
  var z=zIc((100-c)/200);
  var n=numIc(e.n);if(isNaN(n)||n!==Math.floor(n)||n<1)return {error:'n'};
  var est,centro,margen,ee;
  if(tipo==='media'){
    var m=numIc(e.media);if(isNaN(m))return {error:'media'};
    var s=numIc(e.sigma);if(isNaN(s)||s<=0)return {error:'sigma'};
    ee=s/Math.sqrt(n);est=centro=m;margen=z*ee;
  }else{
    var met=e.metodo===undefined?'wald':e.metodo;
    if(met!=='wald'&&met!=='wilson')return {error:'metodo'};
    var k=numIc(e.exitos);if(isNaN(k)||k!==Math.floor(k)||k<0||k>n)return {error:'exitos'};
    var p=k/n;est=p;ee=Math.sqrt(p*(1-p)/n);
    if(met==='wald'){centro=p;margen=z*ee;}
    else{var den=1+z*z/n;centro=(p+z*z/(2*n))/den;margen=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den;}
  }
  return {resultado:margen,margen:margen,inferior:centro-margen,superior:centro+margen,estimacion:est,z:z,error_estandar:ee};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
