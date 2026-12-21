/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/decimal_fraccion.py (BigInt internamente) */
var LIM_CIFRAS=15,LIM_NUM=1e12,LIM_DEN=1e6,MOSTRAR=40;
function entDf(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.floor(v)===v&&v>=lo&&v<=hi)?v:NaN;
}
function mcdDf(a,b){while(b){var t=a%b;a=b;b=t;}return a;}
function aDecimalDf(n,d){
  var neg=n<0n,q,r,vistos={},dig=[],ante,per,txt,la,lp,trunc=false;
  if(neg)n=-n;
  q=n/d;r=n%d;
  while(r!==0n&&vistos[r.toString()]===undefined){vistos[r.toString()]=dig.length;r*=10n;dig.push((r/d).toString());r%=d;}
  if(r===0n){ante=dig.join('');per='';}else{ante=dig.slice(0,vistos[r.toString()]).join('');per=dig.slice(vistos[r.toString()]).join('');}
  la=ante.length;lp=per.length;
  if(la+lp>MOSTRAR){
    var pt;trunc=true;
    if(la>=MOSTRAR){ante=ante.slice(0,MOSTRAR);pt='';}else pt=per.slice(0,MOSTRAR-la);
    txt=q.toString()+'.'+ante+(pt?'('+pt+'…)':'…');
  }else txt=q.toString()+((ante||per)?'.'+ante+(per?'('+per+')':''):'');
  return {txt:(neg&&n!==0n?'-':'')+txt,la:la,lp:lp,trunc:trunc};
}
function detalle(e){
  var n,d,m;
  if(e.modo==='decimal'){
    if(typeof e.valor!=='string')return {error:'valor'};
    m=/^(-)?(\d+)(?:[.,](\d*)(?:\((\d+)\))?)?$/.exec(e.valor.trim().replace(/ /g,''));
    if(!m)return {error:'valor'};
    var ent=m[2],ante0=m[3]||'',per0=m[4]||'';
    if(ent.length+ante0.length+per0.length>LIM_CIFRAS)return {error:'largo'};
    if(per0){n=BigInt(ent+ante0+per0)-BigInt(ent+ante0);d=(10n**BigInt(ante0.length))*(10n**BigInt(per0.length)-1n);}
    else{n=BigInt(ent+ante0);d=10n**BigInt(ante0.length);}
    if(m[1])n=-n;
  }else if(e.modo==='fraccion'){
    var a=entDf(e.num,-LIM_NUM,LIM_NUM),b=entDf(e.den,1,LIM_DEN);
    if(isNaN(a))return {error:'num'};
    if(isNaN(b))return {error:'den'};
    n=BigInt(a);d=BigInt(b);
  }else return {error:'modo'};
  var an=n<0n?-n:n,g=mcdDf(an,d);if(g===0n)g=d;
  var nr=n/g,dr=d/g,anr=nr<0n?-nr:nr,t=aDecimalDf(nr,dr);
  return {
    resultado:Number(nr)/Number(dr),num:Number(nr),den:Number(dr),mcd:Number(g),
    entero:Number(anr/dr),resto:Number(anr%dr),negativo:nr<0n,decimal:t.txt,
    periodico:t.lp>0,long_antiperiodo:t.la,long_periodo:t.lp,truncado:t.trunc
  };
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
