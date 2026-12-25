/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/probabilidad_condicionada_bayes.py. */
function numProb(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&v>=0&&v<=1)?v:NaN;
}
function detalle(e){
  var pa=numProb(e.pa);if(isNaN(pa))return {error:'pa'};
  var pba=numProb(e.pba);if(isNaN(pba))return {error:'pba'};
  var pbna=numProb(e.pbna);if(isNaN(pbna))return {error:'pbna'};
  var pna=1-pa,ab=pa*pba,anb=pa*(1-pba),nab=pna*pbna,nanb=pna*(1-pbna),pb=ab+nab,pnb=anb+nanb;
  if(!(pb>0))return {error:'pb0'};
  return {resultado:ab/pb,p_b:pb,p_no_b:pnb,p_a_y_b:ab,p_a_y_no_b:anb,p_no_a_y_b:nab,p_no_a_y_no_b:nanb,
    p_no_a_dado_b:nab/pb,p_a_dado_no_b:pnb>0?anb/pnb:null};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
