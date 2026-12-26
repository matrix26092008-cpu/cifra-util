/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/radiacion_cuerpo_negro.py. */
var SIGMA_CN=5.670374419e-8,B_WIEN_CN=2.897771955e-3;
function numCn(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=max?v:NaN;
}
function detalle(e){
  var modo=e.modo,temp,lam;
  if(modo!=='t'&&modo!=='l')return {error:'modo'};
  if(modo==='t'){
    temp=numCn(e.t,1e9);if(isNaN(temp))return {error:'t'};
    lam=B_WIEN_CN/temp*1e9;
  }else{
    lam=numCn(e.l,1e12);if(isNaN(lam))return {error:'l'};
    temp=B_WIEN_CN/(lam*1e-9);if(temp>1e9)return {error:'l'};
  }
  var area=numCn(e.a,1e30);if(isNaN(area))return {error:'a'};
  var ex=SIGMA_CN*Math.pow(temp,4);
  return {resultado:modo==='t'?ex:temp,temperatura:temp,longitud_onda_nm:lam,exitancia:ex,potencia:ex*area};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
