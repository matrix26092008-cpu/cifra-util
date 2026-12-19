/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/discos_barra_ipf.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var DISCOS=[25,20,15,10,5,2.5,1.25],CLAVES=['d25','d20','d15','d10','d5','d2_5','d1_25'];
function detalle(e){
  var p=num(e.peso_total),col=e.collares===undefined?'si':e.collares;
  if(col!=='si'&&col!=='no')return {error:'collares'};
  var base=col==='si'?25:20;
  if(!(p>=base&&p<=1000))return {error:'peso_total'};
  if(Math.abs(p/2.5-Math.round(p/2.5))>1e-9)return {error:'multiplo'};
  var resto=Math.round((p-base)/2/1.25),r={base:base,por_lado:(p-base)/2},n=0;
  for(var i=0;i<DISCOS.length;i++){var u=Math.round(DISCOS[i]/1.25);r[CLAVES[i]]=Math.floor(resto/u);resto-=r[CLAVES[i]]*u;n+=r[CLAVES[i]];}
  r.discos_total=n*2;r.discos_lado=n;return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.discos_lado;}
