/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/indice_calor.py.
   Regresión de Rothfusz con los ajustes del NWS/NOAA (Weather Prediction Center, «The Heat Index Equation»). T en °F, HR en %. */
function has(x){return x!==undefined&&x!==null&&x!=="";}
function num(x){return has(x)?Number(x):NaN;}
function detalle(e){
  var t=has(e.temperatura),tf=has(e.temperatura_f);
  if(t===tf)return {error:'temperatura'};
  var u=tf?'f':'c',T=tf?num(e.temperatura_f):num(e.temperatura)*1.8+32,rh=num(e.humedad);
  if(!(T>=68-1e-9&&T<=122+1e-9))return {error:'temperatura'};
  if(!(rh>=0&&rh<=100))return {error:'humedad'};
  var hi,metodo='regresion',aj=0,simple=0.5*(T+61+(T-68)*1.2+rh*0.094);
  if((simple+T)/2<80){hi=simple;metodo='simple';}
  else{
    hi=-42.379+2.04901523*T+10.14333127*rh-0.22475541*T*rh-0.00683783*T*T-0.05481717*rh*rh+0.00122874*T*T*rh+0.00085282*T*rh*rh-0.00000199*T*T*rh*rh;
    if(rh<13&&T>=80&&T<=112)aj=-((13-rh)/4)*Math.sqrt((17-Math.abs(T-95))/17);
    else if(rh>85&&T>=80&&T<=87)aj=((rh-85)/10)*((87-T)/5);
    hi+=aj;
  }
  var c=function(x){return (x-32)/1.8;};
  var r={sensacion_f:hi,sensacion_c:c(hi),temperatura_c:c(T),temperatura_f:T,metodo:metodo,ajuste_f:aj,aplica_tabla:T>=80&&T<=110&&rh>=40};
  r.sensacion=u==='c'?r.sensacion_c:hi;
  r.diferencia=u==='c'?r.sensacion_c-r.temperatura_c:hi-T;
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.sensacion;}
