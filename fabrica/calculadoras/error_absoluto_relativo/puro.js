/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/error_absoluto_relativo.py. */
function numErr(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  x=Number(x);return isFinite(x)&&(x===0||(Math.abs(x)>=1e-12&&Math.abs(x)<=1e12))?x:null;
}
function detalle(e){
  var modo=e.modo===undefined?'valor':e.modo,dif,ea,base,minimo,maximo;
  if(modo==='valor'){
    var v=numErr(e.real);if(v===null||v===0)return {error:'real'};
    var ap=numErr(e.aproximado);if(ap===null)return {error:'aproximado'};
    dif=ap-v;ea=Math.abs(dif);base=Math.abs(v);minimo=Math.min(v,ap);maximo=Math.max(v,ap);
  }else if(modo==='incertidumbre'){
    var m=numErr(e.medida);if(m===null||m===0)return {error:'medida'};
    ea=numErr(e.incertidumbre);if(ea===null||ea<0)return {error:'incertidumbre'};
    dif=0;base=Math.abs(m);minimo=m-ea;maximo=m+ea;
  }else return {error:'modo'};
  var er=ea/base;
  return {resultado:100*er,absoluto:ea,relativo:er,diferencia:dif,minimo:minimo,maximo:maximo};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
