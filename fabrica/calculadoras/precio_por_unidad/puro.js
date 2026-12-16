/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/precio_por_unidad.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var UNI={g:['kg',1,1000],kg:['kg',1,1],ml:['l',1,1000],cl:['l',1,100],l:['l',1,1],ud:['ud',1,1]};
function ppu(p,c,u,k){
  p=num(p);c=num(c);
  if(!(p>0&&p<=1e6))return {error:'precio_'+k};
  if(!(c>0&&c<=1e6))return {error:'cantidad_'+k};
  if(!UNI.hasOwnProperty(u))return {error:'unidad_'+k};
  return {v:p*UNI[u][2]/(c*UNI[u][1]),b:UNI[u][0]};
}
function vacio(x){return x===''||x===null||x===undefined;}
function detalle(e){
  var of=[['a',e.precio_a,e.cantidad_a,e.unidad_a],['b',e.precio_b,e.cantidad_b,e.unidad_b]];
  if(!(vacio(e.precio_c)&&vacio(e.cantidad_c)))of.push(['c',e.precio_c,e.cantidad_c,e.unidad_c]);
  var val={},base=null,i,r;
  for(i=0;i<of.length;i++){
    r=ppu(of[i][1],of[i][2],of[i][3],of[i][0]);
    if(r.error)return r;
    if(base!==null&&r.b!==base)return {error:'unidad_'+of[i][0]};
    base=r.b;val[of[i][0]]=r.v;
  }
  var ks=Object.keys(val),mn=Infinity,mx=-Infinity;
  ks.forEach(function(k){mn=Math.min(mn,val[k]);mx=Math.max(mx,val[k]);});
  var mej=ks.filter(function(k){return Math.abs(val[k]-mn)<=1e-9*Math.max(1,mn);});
  return {unidad_base:base,ppu_a:val.a,ppu_b:val.b,ppu_c:val.c===undefined?null:val.c,mejor:mej[0],empate:mej.length>1,mejor_ppu:mn,ahorro_pct:(mx-mn)/mx*100};
}
function calcular(e){var d=detalle(e);return d.error?null:d.mejor_ppu;}
