/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/gravitacion_universal.py. */
var G_GRAV=6.67430e-11;
function numGv(x,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=max?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['f','r','m'].indexOf(modo)<0)return {error:'modo'};
  var m1=numGv(e.m1,1e45),m2,r,fuerza;if(isNaN(m1))return {error:'m1'};
  if(modo==='f'){
    m2=numGv(e.m2,1e45);if(isNaN(m2))return {error:'m2'};
    r=numGv(e.r,1e30);if(isNaN(r))return {error:'r'};
    fuerza=G_GRAV*m1*m2/(r*r);
  }else if(modo==='r'){
    m2=numGv(e.m2,1e45);if(isNaN(m2))return {error:'m2'};
    fuerza=numGv(e.f,1e60);if(isNaN(fuerza))return {error:'f'};
    r=Math.sqrt(G_GRAV*m1*m2/fuerza);
  }else{
    r=numGv(e.r,1e30);if(isNaN(r))return {error:'r'};
    fuerza=numGv(e.f,1e60);if(isNaN(fuerza))return {error:'f'};
    m2=fuerza*r*r/(G_GRAV*m1);
  }
  var res={f:fuerza,r:r,m:m2}[modo];
  if(![res,fuerza,m2,r].every(function(x){return isFinite(x)&&x>0;}))return {error:'rango'};
  return {resultado:res,fuerza:fuerza,masa2:m2,distancia:r,campo:G_GRAV*m1/(r*r),fuerza_doble:fuerza/4};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
