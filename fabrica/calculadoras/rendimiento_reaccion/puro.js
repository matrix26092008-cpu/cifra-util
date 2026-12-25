/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/rendimiento_reaccion.py. */
var UNIDADES=['mg','g','kg','mol'],LIMITE=1e12;
function num(x,abierto,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=0&&v<=(max===undefined?LIMITE:max)&&!(abierto&&v===0)?v:NaN;
}
function detalle(e){
  var mo=e.modo;if(['rend','real','teorico'].indexOf(mo)<0)return {error:'modo'};
  var um=e.um===undefined?'g':e.um;if(UNIDADES.indexOf(um)<0)return {error:'um'};
  var real,teo,rend;
  if(mo==='rend'){
    real=num(e.real,false);if(isNaN(real))return {error:'real'};
    teo=num(e.teorico,true);if(isNaN(teo))return {error:'teorico'};
    rend=real/teo*100;
  }else if(mo==='real'){
    teo=num(e.teorico,true);if(isNaN(teo))return {error:'teorico'};
    rend=num(e.rend,false,100);if(isNaN(rend))return {error:'rend'};
    real=teo*rend/100;
  }else{
    real=num(e.real,true);if(isNaN(real))return {error:'real'};
    rend=num(e.rend,true,100);if(isNaN(rend))return {error:'rend'};
    teo=real*100/rend;
  }
  var s={rend:rend,real:real,teorico:teo,diferencia:teo-real};
  s.resultado=s[mo];
  return s;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
