/* Principio de Arquímedes: empuje, peso aparente y flotación. Misma lógica que formulas/principio_arquimedes.py. */
function _num(x,campo,maximo,cero){
  if(typeof x==='boolean'||x===undefined||x===null||String(x).trim()==='')throw campo;
  var n=Number(x);
  if(!isFinite(n)||!(n>=0&&n<=maximo)||(n===0&&!cero))throw campo;
  return n;
}
function detalle(e){
  try{
    var v=_num(e.v,'v',1e9),rc=_num(e.rc,'rc',1e5),rf=_num(e.rf,'rf',1e5),g=_num(e.g,'g',100);
    var peso=rc*v/1000*g,total=rf*v/1000*g,fr=1,empuje=total,aparente=peso-total,estado=rc>rf?'hunde':'equilibrio';
    if(rc<rf){fr=rc/rf;empuje=peso;aparente=0;estado='flota';}
    return {empuje:empuje,peso:peso,aparente:aparente,sumergido_pct:fr*100,v_sum:v*fr,empuje_total:total,estado:estado,resultado:empuje};
  }catch(c){if(typeof c==='string')return {error:c};throw c;}
}
function calcular(e){var d=detalle(e);return d.error?d:d.resultado;}
