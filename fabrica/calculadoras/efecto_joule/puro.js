/* Efecto Joule: P = I²·R = V²/R, Q = P·t. Misma lógica que formulas/efecto_joule.py. */
function _num(x,campo,cero){
  if(typeof x==='boolean'||x===undefined||x===null||String(x).trim()==='')throw campo;
  var n=Number(x);
  if(!isFinite(n)||!(n>=0&&n<=1e9)||(n===0&&!cero))throw campo;
  return n;
}
function detalle(e){
  try{
    var modo=e.modo;if(modo!=='ri'&&modo!=='rv')throw 'modo';
    var r=_num(e.r,'r',false),i,v;
    if(modo==='ri'){i=_num(e.i,'i',true);v=i*r;}else{v=_num(e.v,'v',true);i=v/r;}
    var t=_num(e.t,'t',true),p=v*i,q=p*t;
    return {p_w:p,q_j:q,q_kj:q/1000,q_kwh:q/3.6e6,i_a:i,v_v:v,resultado:q};
  }catch(c){if(typeof c==='string')return {error:c};throw c;}
}
function calcular(e){var d=detalle(e);return d.error?d:d.resultado;}
