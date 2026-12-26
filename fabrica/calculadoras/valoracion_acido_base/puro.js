/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/valoracion_acido_base.py. */
function numVal(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=1e-12&&v<=1e12?v:NaN;
}
function coefVal(x){var v=numVal(x);return v===Math.floor(v)&&v>=1&&v<=10?v:NaN;}
function detalle(e){
  var mo=e.modo;if(mo!=='acido'&&mo!=='base')return {error:'modo'};
  var x={},k=['ct','vt','vx'],i;
  for(i=0;i<k.length;i++){x[k[i]]=numVal(e[k[i]]);if(isNaN(x[k[i]]))return {error:k[i]};}
  var na=coefVal(e.na===undefined?1:e.na),nb=coefVal(e.nb===undefined?1:e.nb);
  if(isNaN(na))return {error:'na'};
  if(isNaN(nb))return {error:'nb'};
  var nx=mo==='acido'?na:nb,nt=mo==='acido'?nb:na;
  var mmolT=x.ct*x.vt,mmolX=mmolT*nx/nt,cx=mmolX/x.vx;
  return {cx:cx,mmol_t:mmolT,mmol_x:mmolX,nx:nx,nt:nt,resultado:cx};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
