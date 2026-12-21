/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/combinatoria.py. Usa BigInt para dar el número exacto. */
function entCo(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.floor(v)===v&&v>=lo&&v<=hi)?v:NaN;
}
function prodCo(desde,hasta){var r=BigInt(1),i;for(i=desde;i<=hasta;i++)r*=BigInt(i);return r;}
function combCo(n,k){var r=BigInt(1),i;if(k>n)return BigInt(0);for(i=1;i<=k;i++)r=r*BigInt(n-k+i)/BigInt(i);return r;}
function detalle(e){
  var m=e.modo;
  if(['permutaciones','variaciones','variaciones_rep','combinaciones','combinaciones_rep'].indexOf(m)<0)return {error:'modo'};
  var rep=m.slice(-4)==='_rep',n=entCo(e.n,rep?1:0,170),k,r,i;
  if(isNaN(n))return {error:'n'};
  if(m==='permutaciones')r=prodCo(1,n);
  else{
    k=entCo(e.k,0,170);if(isNaN(k))return {error:'k'};
    if(!rep&&k>n)return {error:'k_mayor'};
    if(m==='variaciones')r=prodCo(n-k+1,n);
    else if(m==='variaciones_rep'){r=BigInt(1);for(i=0;i<k;i++)r*=BigInt(n);}
    else if(m==='combinaciones')r=combCo(n,k);
    else r=combCo(n+k-1,k);
  }
  if(r>BigInt('1'+'0'.repeat(300)))return {error:'desborde'};
  var s=r.toString();
  return {resultado:Number(s),exacto:s,cifras:s.length};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
