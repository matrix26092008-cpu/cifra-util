/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/colisiones_1d.py. */
function numChoque(v,tope,positivo){
  if(v===''||v===null||v===undefined||typeof v==='boolean')return null;
  v=Number(v);return isFinite(v)&&Math.abs(v)<=tope&&(!positivo||v>0)?v+0:null;
}
function detalle(e){
  var tipo=e.tipo===undefined?'elastico':e.tipo;
  if(tipo!=='elastico'&&tipo!=='inelastico')return {error:'tipo'};
  var m1=numChoque(e.m1,1e9,true);if(m1===null)return {error:'m1'};
  var u1=numChoque(e.u1,1e6,false);if(u1===null)return {error:'u1'};
  var m2=numChoque(e.m2,1e9,true);if(m2===null)return {error:'m2'};
  var u2=numChoque(e.u2,1e6,false);if(u2===null)return {error:'u2'};
  if(!(u1>u2))return {error:'sin_choque'};
  var m=m1+m2,p=m1*u1+m2*u2,v1,v2;
  if(tipo==='elastico'){v1=((m1-m2)*u1+2*m2*u2)/m;v2=((m2-m1)*u2+2*m1*u1)/m;}
  else{v1=v2=p/m;}
  var antes=0.5*m1*u1*u1+0.5*m2*u2*u2,despues=0.5*m1*v1*v1+0.5*m2*v2*v2;
  var perdida=tipo==='elastico'?0:0.5*m1*m2/m*(u1-u2)*(u1-u2);
  return {v1:v1+0,v2:v2+0,p:p+0,ec_antes:antes,ec_despues:despues,perdida:perdida};
}
function calcular(e){var d=detalle(e);return d.error?null:d.v1;}
