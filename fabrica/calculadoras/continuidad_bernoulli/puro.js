/* Continuidad y Bernoulli para un fluido ideal. Misma lógica que formulas/continuidad_bernoulli.py. */
function _num(x,campo,minimo,maximo,abierto){
  if(typeof x==='boolean'||x===undefined||x===null||String(x).trim()==='')throw campo;
  var n=Number(x);
  if(!isFinite(n)||!(n>=minimo&&n<=maximo)||(abierto&&n===minimo))throw campo;
  return n;
}
function detalle(e){
  try{
    var d1=_num(e.d1,'d1',0,1000,true),d2=_num(e.d2,'d2',0,1000,true),v1=_num(e.v1,'v1',0,1000),
      p1=_num(e.p1,'p1',0,1e6,true),rho=_num(e.rho,'rho',0,1e5,true),dz=_num(e.dz,'dz',-1e4,1e4),g=_num(e.g,'g',0,100,true);
    var v2=v1*Math.pow(d1/d2,2),q=v1*Math.PI*Math.pow(d1/200,2)*1000,
      p2=p1+(rho*(v1*v1-v2*v2)/2-rho*g*dz)/1000;
    if(p2<0)throw 'p2';
    return {p2_kpa:p2,v2:v2,q_ls:q,dp_kpa:p2-p1,resultado:p2};
  }catch(c){if(typeof c==='string')return {error:c};throw c;}
}
function calcular(e){var d=detalle(e);return d.error?d:d.resultado;}
