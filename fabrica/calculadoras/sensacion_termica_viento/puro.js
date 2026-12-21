/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/sensacion_termica_viento.py.
   Wind chill del NWS: 35.74 + 0.6215·T − 35.75·V^0.16 + 0.4275·T·V^0.16, con T en °F y V en mph (definida con T ≤ 50 °F y V > 3 mph). */
var KMH_MPH=1.609344;
function has(x){return x!==undefined&&x!==null&&x!=="";}
function num(x){return has(x)?Number(x):NaN;}
function detalle(e){
  var t=has(e.temperatura),tf=has(e.temperatura_f);
  if(t===tf)return {error:'temperatura'};
  var u=tf?'f':'c',T=tf?num(e.temperatura_f):num(e.temperatura)*1.8+32;
  var v=has(e.viento),vm=has(e.viento_mph);
  if(v===vm)return {error:'viento'};
  var V=vm?num(e.viento_mph):num(e.viento)/KMH_MPH;
  if(!(T>=-58-1e-9&&T<=50+1e-9))return {error:'temperatura'};
  if(!(V>3&&V<=100+1e-9))return {error:'viento'};
  var p=Math.pow(V,0.16),wc=35.74+0.6215*T-35.75*p+0.4275*T*p,c=function(x){return (x-32)/1.8;};
  var r={sensacion_f:wc,sensacion_c:c(wc),temperatura_c:c(T),temperatura_f:T,viento_mph:V,viento_kmh:V*KMH_MPH};
  r.sensacion=u==='c'?r.sensacion_c:wc;
  r.diferencia=u==='c'?r.sensacion_c-r.temperatura_c:wc-T;
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.sensacion;}
