/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/nivel_sonoro_decibelios.py. */
var I_REF=1e-12;
function numSon(x,mn,mx){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>=mn&&n<=mx?n:NaN;
}
function detalle(e){
  var mo=e.modo,I,L;if(mo!=='n'&&mo!=='i')return {error:'modo'};
  if(mo==='n'){I=numSon(e.i,1e-20,1e8);if(isNaN(I))return {error:'i'};L=10*Math.log10(I/I_REF);}
  else{L=numSon(e.l,-80,200);if(isNaN(L))return {error:'l'};I=I_REF*Math.pow(10,L/10);}
  return {l:L,i:I,razon:I/I_REF,l2:L+10*Math.log10(2),l10:L+10,resultado:mo==='n'?L:I};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
