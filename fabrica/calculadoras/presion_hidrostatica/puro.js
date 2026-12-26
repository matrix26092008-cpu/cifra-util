/* Presión total y profundidad en un líquido en reposo: p = p0 + ρ·g·h. Misma lógica que formulas/presion_hidrostatica.py. */
function _num(x,campo,maximo,cero){
  if(typeof x==='boolean'||x===undefined||x===null||String(x).trim()==='')throw campo;
  var n=Number(x);
  if(!isFinite(n)||!(n>=0&&n<=maximo)||(n===0&&!cero))throw campo;
  return n;
}
function detalle(e){
  try{
    var modo=e.modo;if(modo!=='p'&&modo!=='h')throw 'modo';
    var rho=_num(e.rho,'rho',1e5),g=_num(e.g,'g',100),p0=_num(e.p0,'p0',1e6,true),h,ph,total;
    if(modo==='p'){h=_num(e.h,'h',1e5,true);ph=rho*g*h/1000;total=p0+ph;}
    else{total=_num(e.p,'p',1e12,true);if(total<p0)throw 'p';ph=total-p0;h=ph*1000/(rho*g);}
    return {ph_kpa:ph,total_kpa:total,h:h,resultado:modo==='p'?total:h};
  }catch(c){if(typeof c==='string')return {error:c};throw c;}
}
function calcular(e){var d=detalle(e);return d.error?d:d.resultado;}
