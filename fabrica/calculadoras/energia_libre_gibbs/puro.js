/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/energia_libre_gibbs.py. */
function detalle(e){
  function num(x){if(typeof x==='boolean'||x===null||x===undefined||String(x).trim()==='')return NaN;var v=Number(x);return isFinite(v)?v:NaN;}
  var dh=num(e.dh),ds=num(e.ds),t=num(e.t);
  if(isNaN(dh)||Math.abs(dh)>1e7)return {error:'dh'};
  if(isNaN(ds)||Math.abs(ds)>1e7)return {error:'ds'};
  if(isNaN(t)||t<=0||t>1e6)return {error:'t'};
  var tds=t*ds/1000,dg=dh-tds;
  if(Math.abs(dg)<=1e-9*Math.max(Math.abs(dh),Math.abs(tds)))dg=0;
  var teq=(ds!==0&&dh!==0&&(dh>0)===(ds>0))?dh*1000/ds:null,reg;
  if(dh===0&&ds===0)reg='equilibrio';else if(dh<=0&&ds>=0)reg='siempre';else if(dh>=0&&ds<=0)reg='nunca';else reg=dh<0?'baja':'alta';
  return {resultado:dg,dg:dg,tds:tds,dh:dh,ds:ds,t:t,teq:teq,signo:dg<0?-1:(dg>0?1:0),regimen:reg};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
