/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/espejo_esferico.py. */
function numEs(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e9&&Math.abs(v)>=1e-6?v:NaN;
}
/* 1 / (1/a - 1/b); null si la diferencia es nula */
function invRestaEs(a,b){
  var d=1/a-1/b;return Math.abs(d)<=1e-12*(Math.abs(1/a)+Math.abs(1/b))?null:1/d;
}
function detalle(e){
  var modo=e.modo,conv=e.conv===undefined?'dc':e.conv;
  if(['i','f','o'].indexOf(modo)<0)return {error:'modo'};
  if(conv!=='rp'&&conv!=='dc')return {error:'conv'};
  var s=conv==='rp'?1:-1,foco=null,dob=null,di=null;
  if(modo!=='f'){foco=s*numEs(e.f);if(isNaN(foco))return {error:'f'};}
  if(modo!=='o'){dob=s*numEs(e.o);if(!(dob>0))return {error:'o'};}
  if(modo!=='i'){di=s*numEs(e.i);if(isNaN(di))return {error:'i'};}
  if(modo==='i'){
    di=invRestaEs(foco,dob);if(di===null)return {error:'foco'};
  }else if(modo==='f'){
    foco=invRestaEs(dob,-di);if(foco===null)return {error:'infinito'};
  }else{
    dob=invRestaEs(foco,di);if(dob===null||dob<0)return {error:'sin_objeto'};
  }
  return {resultado:s*{i:di,f:foco,o:dob}[modo],f:s*foco,objeto:s*dob,imagen:s*di,aumento:-di/dob,radio:2*s*foco,concavo:foco>0?1:0,real:di>0?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
