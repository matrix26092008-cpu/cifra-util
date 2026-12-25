/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/porcentaje_masa_disolucion.py. */
function numPos(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e12?v:NaN;
}
function detalle(e){
  var mo=e.modo,pide={masa:['s','t'],volumen:['s','t'],disolvente:['s','d'],soluto_masa:['p','t'],soluto_vol:['p','t']};
  if(!pide.hasOwnProperty(mo))return {error:'modo'};
  var x={},i,k;
  for(i=0;i<pide[mo].length;i++){k=pide[mo][i];x[k]=numPos(e[k]);if(isNaN(x[k]))return {error:k};}
  var soluto,total,pct;
  if(mo==='masa'||mo==='volumen'){
    if(x.s>x.t)return {error:'s'};
    soluto=x.s;total=x.t;pct=soluto/total*100;
  }else if(mo==='disolvente'){
    soluto=x.s;total=x.s+x.d;pct=soluto/total*100;
  }else{
    if(x.p>100)return {error:'p'};
    pct=x.p;total=x.t;soluto=pct*total/100;
  }
  var sal={resultado:mo.indexOf('soluto')===0?soluto:pct,pct:pct,soluto:soluto,total:total};
  if(mo!=='volumen'&&mo!=='soluto_vol')sal.resto=total-soluto;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
