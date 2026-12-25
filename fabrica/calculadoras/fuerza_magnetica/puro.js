/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/fuerza_magnetica.py. */
var E_EL=1.602176634e-19,C_LUZ=299792458;
var U_CAR={c:1,mc:1e-3,uc:1e-6,nc:1e-9,e:E_EL},U_VEL={ms:1,kms:1e3},U_CAM={t:1,mt:1e-3,ut:1e-6};
var U_MAS={kg:1,me:9.1093837139e-31,mp:1.67262192595e-27,u:1.66053906892e-27},U_LON={m:1,cm:1e-2};
function numMag(x,fac,mn,mx){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);if(!isFinite(n))return NaN;var v=n*fac;return v>=mn&&v<=mx?v:NaN;
}
function detalle(e){
  var mo=e.modo;if(mo!=='q'&&mo!=='i')return {error:'modo'};
  function un(v,def,t){var u=v===undefined?def:v;return t.hasOwnProperty(u)?t[u]:null;}
  var ub=un(e.ub,'t',U_CAM);if(ub===null)return {error:'ub'};
  var B=numMag(e.b,ub,0,1e12);if(isNaN(B))return {error:'b'};
  var a=numMag(e.ang===undefined?90:e.ang,1,0,180);if(isNaN(a))return {error:'ang'};
  var s=(a===0||a===180)?0:Math.sin(a*Math.PI/180),r=null,fmax;
  if(mo==='q'){
    var uq=un(e.uq,'uc',U_CAR);if(uq===null)return {error:'uq'};
    var Q=numMag(e.q,uq,-1e12,1e12);if(isNaN(Q))return {error:'q'};Q=Math.abs(Q);
    var uv=un(e.uv,'ms',U_VEL);if(uv===null)return {error:'uv'};
    var V=numMag(e.v,uv,0,C_LUZ);if(isNaN(V))return {error:'v'};
    fmax=Q*V*B;
    if(e.m!==undefined&&e.m!==null&&e.m!==''){
      var um=un(e.um,'kg',U_MAS);if(um===null)return {error:'um'};
      var M=numMag(e.m,um,0,1e12);if(isNaN(M)||M<=0)return {error:'m'};
      if(Q>0&&B>0&&V*s>0)r=M*V*s/(Q*B);
    }
  }else{
    var I=numMag(e.i,1,-1e12,1e12);if(isNaN(I))return {error:'i'};I=Math.abs(I);
    var ul=un(e.ul,'m',U_LON);if(ul===null)return {error:'ul'};
    var L=numMag(e.l,ul,0,1e12);if(isNaN(L))return {error:'l'};
    fmax=B*I*L;
  }
  var F=fmax*s;
  return {f:F,fmax:fmax,sen:s,r:r,resultado:F};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
