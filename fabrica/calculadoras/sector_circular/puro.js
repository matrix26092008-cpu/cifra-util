/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/sector_circular.py */
function numSc(x,min,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=min&&v<=max?v:NaN;
}
function detalle(e){
  var u=e.unidad===undefined?'grados':e.unidad;
  if(u!=='grados'&&u!=='rad')return {error:'unidad'};
  var r=numSc(e.radio,1e-6,1e9);if(isNaN(r))return {error:'radio'};
  var a=numSc(e.angulo,1e-6,(u==='grados'?360:2*Math.PI)+1e-9);if(isNaN(a))return {error:'angulo'};
  var rad=u==='grados'?a*Math.PI/180:a,arco=r*rad;
  return {arco:arco,area:r*r*rad/2,perimetro:arco+2*r,rad:rad,grados:rad*180/Math.PI,fraccion:rad/(2*Math.PI)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.arco;}
