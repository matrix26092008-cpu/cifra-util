/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/campo_potencial_electrico.py. */
var EPS0=8.8541878188e-12;
var UQ_CAM={c:1,mc:1e-3,uc:1e-6,nc:1e-9},UR_CAM={m:1,cm:1e-2,mm:1e-3},UU_CAM={v:1,kv:1e3};
function numCam(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&Math.abs(n)<=1e9?n:NaN;
}
function uniCam(x,def){return x===undefined?def:x;}
function detalle(e){
  var modo=uniCam(e.modo,'p');
  if(modo==='p'){
    var uq=uniCam(e.uq,'nc'),ur=uniCam(e.ur,'cm');
    if(!UQ_CAM.hasOwnProperty(uq))return {error:'q'};
    if(!UR_CAM.hasOwnProperty(ur))return {error:'r'};
    var q=numCam(e.q),r=numCam(e.r);
    if(isNaN(q))return {error:'q'};
    if(isNaN(r))return {error:'r'};
    q*=UQ_CAM[uq];r*=UR_CAM[ur];
    if(!(r>=1e-15))return {error:'r'};
    var k=1/(4*Math.PI*EPS0);
    return {resultado:k*Math.abs(q)/(r*r),v:q?k*q/r:0,signo:q===0?0:(q>0?1:-1),k:k,dist_m:r};
  }
  if(modo==='u'){
    var uu=uniCam(e.uu,'v'),ud=uniCam(e.ud,'cm');
    if(!UU_CAM.hasOwnProperty(uu))return {error:'u'};
    if(!UR_CAM.hasOwnProperty(ud))return {error:'d'};
    var u=numCam(e.u),d=numCam(e.d);
    if(isNaN(u))return {error:'u'};
    if(isNaN(d))return {error:'d'};
    u*=UU_CAM[uu];d*=UR_CAM[ud];
    if(!(d>=1e-15))return {error:'d'};
    return {resultado:Math.abs(u)/d,v:u,dist_m:d};
  }
  return {error:'modo'};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
