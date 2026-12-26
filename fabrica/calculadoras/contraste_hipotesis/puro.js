/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/contraste_hipotesis.py. */
function numCon(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e9?v:NaN;
}
/* erfc: serie para |t| < 2,5 y fracción continua para las colas */
function erfcCon(t){
  if(t<0)return 2-erfcCon(-t);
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
function colaCon(z){return 0.5*erfcCon(z/Math.SQRT2);}
function criticoCon(area){
  var a=-40,b=40,i,m;
  for(i=0;i<100;i++){m=(a+b)/2;if(colaCon(m)>area)a=m;else b=m;}
  return (a+b)/2;
}
function detalle(e){
  var tipo=e.tipo===undefined?'media':e.tipo,cola=e.cola===undefined?'bilateral':e.cola;
  if(tipo!=='media'&&tipo!=='proporcion')return {error:'tipo'};
  if(cola!=='bilateral'&&cola!=='derecha'&&cola!=='izquierda')return {error:'cola'};
  var media,mu0,sigma,p0,exitos,ok=1;
  if(tipo==='media'){
    media=numCon(e.media);if(isNaN(media))return {error:'media'};
    mu0=numCon(e.mu0);if(isNaN(mu0))return {error:'mu0'};
    sigma=numCon(e.sigma);if(isNaN(sigma)||sigma<=0)return {error:'sigma'};
  }else{
    p0=numCon(e.p0);if(isNaN(p0)||p0<=0||p0>=1)return {error:'p0'};
  }
  var n=numCon(e.n);if(isNaN(n)||n!==Math.floor(n)||n<1)return {error:'n'};
  if(tipo==='proporcion'){exitos=numCon(e.exitos);if(isNaN(exitos)||exitos!==Math.floor(exitos)||exitos<0||exitos>n)return {error:'exitos'};}
  var alfa=numCon(e.alfa);if(isNaN(alfa)||alfa<0.000001||alfa>0.5)return {error:'alfa'};
  var est,nulo,ee;
  if(tipo==='media'){est=media;nulo=mu0;ee=sigma/Math.sqrt(n);}
  else{est=exitos/n;nulo=p0;ee=Math.sqrt(p0*(1-p0)/n);ok=n>30&&Math.min(n*p0,n*(1-p0))>=5-1e-9?1:0;}
  var z=(est-nulo)/ee,p,zc;
  if(cola==='bilateral'){p=2*colaCon(Math.abs(z));zc=criticoCon(alfa/2);}
  else if(cola==='derecha'){p=colaCon(z);zc=criticoCon(alfa);}
  else{p=colaCon(-z);zc=-criticoCon(alfa);}
  p=Math.min(1,p);
  return {resultado:z,z:z,p_valor:p,rechaza:p<=alfa?1:0,z_critico:zc,estimacion:est,error_estandar:ee,aproximacion_ok:ok};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
