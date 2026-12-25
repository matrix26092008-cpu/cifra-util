/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/reactivo_limitante.py. */
function detalle(e){
  function num(x){if(typeof x==='boolean'||x===null||x===undefined||x==='')return NaN;var v=Number(x);return isFinite(v)&&v>0&&v<=1e9?v:NaN;}
  var g=[['coef',['ca','cb','cp']],['masa',['ga','gb']],['molar',['Ma','Mb','Mp']]],x={},i,j;
  for(i=0;i<g.length;i++)for(j=0;j<g[i][1].length;j++){var k=g[i][1][j];x[k]=num(e[k]);if(isNaN(x[k]))return {error:g[i][0]};}
  var na=x.ga/x.Ma,nb=x.gb/x.Mb,xa=na/x.ca,xb=nb/x.cb,xi=Math.min(xa,xb);
  var lim=Math.abs(xa-xb)<=1e-9*Math.max(xa,xb)?0:(xa<xb?1:2);
  var ua=lim!==2?x.ga:xi*x.ca*x.Ma,ub=lim!==1?x.gb:xi*x.cb*x.Mb,p=xi*x.cp*x.Mp;
  return {resultado:p,producto:p,moles_producto:xi*x.cp,limitante:lim,avance:xi,moles_a:na,moles_b:nb,
    usa_a:ua,usa_b:ub,sobra_a:x.ga-ua,sobra_b:x.gb-ub,sobra:(x.ga-ua)+(x.gb-ub)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
