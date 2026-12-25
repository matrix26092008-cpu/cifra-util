/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/lente_delgada.py. */
function numLd(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e9&&Math.abs(v)>=1e-6?v:NaN;
}
/* 1 / (1/a - 1/b); null si la diferencia es nula */
function invRestaLd(a,b){
  var d=1/a-1/b;return Math.abs(d)<=1e-12*(Math.abs(1/a)+Math.abs(1/b))?null:1/d;
}
function detalle(e){
  var modo=e.modo,conv=e.conv===undefined?'rp':e.conv;
  if(['i','f','o'].indexOf(modo)<0)return {error:'modo'};
  if(conv!=='rp'&&conv!=='dc')return {error:'conv'};
  var signo=conv==='rp'?1:-1,foco=null,dob=null,di=null;
  if(modo!=='f'){foco=numLd(e.f);if(isNaN(foco))return {error:'f'};}
  if(modo!=='o'){dob=signo*numLd(e.o);if(!(dob>0))return {error:'o'};}
  if(modo!=='i'){di=numLd(e.i);if(isNaN(di))return {error:'i'};}
  if(modo==='i'){
    di=invRestaLd(foco,dob);if(di===null)return {error:'foco'};
  }else if(modo==='f'){
    foco=invRestaLd(dob,-di);if(foco===null)return {error:'infinito'};
  }else{
    dob=invRestaLd(foco,di);if(dob===null||dob<0)return {error:'sin_objeto'};
  }
  var objeto=signo*dob;
  return {resultado:{i:di,f:foco,o:objeto}[modo],f:foco,objeto:objeto,imagen:di,aumento:-di/dob,potencia:100/foco,real:di>0?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
