/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/nota_media_ponderada.py */
function numNp(x){return (typeof x==='number'&&isFinite(x))?x:NaN;}
function detalle(e){
  if(e.modo!=='media'&&e.modo!=='necesaria')return {error:'modo'};
  var N=e.notas,P=e.pesos;
  if(!Array.isArray(N)||!Array.isArray(P)||N.length!==P.length||N.length===0)return {error:'notas'};
  var sp=0,suma=0,i;
  for(i=0;i<N.length;i++){
    var n=numNp(N[i]),p=numNp(P[i]);
    if(!(n>=0&&n<=10))return {error:'notas'};
    if(!(p>=0&&p<=1e6))return {error:'pesos'};
    sp+=p;suma+=n*p;
  }
  if(!(sp>0))return {error:'pesos'};
  var r={media:suma/sp,suma_pesos:sp,suma_ponderada:suma};
  if(e.modo==='necesaria'){
    var pe=numNp(e.peso_examen),ob=numNp(e.objetivo);
    if(!(pe>0&&pe<=1e6))return {error:'peso_examen'};
    if(!(ob>=0&&ob<=10))return {error:'objetivo'};
    var x=(ob*(sp+pe)-suma)/pe;
    r.necesaria=Math.max(x,0);r.necesaria_bruta=x;r.alcanzable=x<=10;r.ya_conseguido=x<=0;r.peso_examen=pe;r.objetivo=ob;
  }
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:(e.modo==='media'?d.media:d.necesaria);}
