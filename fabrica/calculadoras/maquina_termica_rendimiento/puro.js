/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/maquina_termica_rendimiento.py. */
function numMt(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=max?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['calor','carnot'].indexOf(modo)<0)return {error:'modo'};
  var rend,cedido=null;
  if(modo==='calor'){
    var q1=numMt(e.q1,1e15);if(isNaN(q1)||q1<=0)return {error:'q1'};
    var w=numMt(e.w,1e15);if(isNaN(w)||w<0||w>q1)return {error:'w'};
    rend=w/q1*100;cedido=q1-w;
  }else{
    var t1=numMt(e.t1,1e9);if(isNaN(t1)||t1<=0)return {error:'t1'};
    var t2=numMt(e.t2,1e9);if(isNaN(t2)||t2<=0||t2>t1)return {error:'t2'};
    rend=(1-t2/t1)*100;
  }
  return {resultado:rend,cedido:cedido,perdido_pct:100-rend};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
