/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/punto_rocio_humedad.py.
   Fórmula de Magnus-Tetens del NWS/NOAA: es = 6.11·10^(7.5·T/(237.3+T)) hPa (T en °C); Td = 237.3·ln(e/6.11)/(7.5·ln10 − ln(e/6.11)); HR = e/es·100. */
function has(x){return x!==undefined&&x!==null&&x!=="";}
function num(x){return has(x)?Number(x):NaN;}
function es(t){return 6.11*Math.pow(10,7.5*t/(237.3+t));}
function detalle(e){
  var t=has(e.temperatura),tf=has(e.temperatura_f);
  if(t===tf)return {error:'temperatura'};
  var u=tf?'f':'c',tc=tf?(num(e.temperatura_f)-32)/1.8:num(e.temperatura);
  if(!(tc*1.8+32>=-40-1e-9&&tc*1.8+32<=122+1e-9))return {error:'temperatura'};
  var h=has(e.humedad),r=has(e.rocio),rf=has(e.rocio_f);
  if(h&&(r||rf))return {error:'humedad'};
  var est=es(tc),hr,td,ev,modo;
  if(h){
    hr=num(e.humedad);if(!(hr>=1&&hr<=100))return {error:'humedad'};
    ev=est*hr/100;var x=Math.log(ev/6.11);td=237.3*x/(7.5*Math.log(10)-x);modo='rocio';
  }else{
    if(r===rf)return {error:'rocio'};
    td=rf?(num(e.rocio_f)-32)/1.8:num(e.rocio);
    if(!(td>=-60-1e-9&&td<=tc+1e-9))return {error:'rocio'};
    ev=es(td);hr=ev/est*100;modo='humedad';
  }
  var o={rocio_c:td,rocio_f:td*1.8+32,humedad:hr,temperatura_c:tc,temperatura_f:tc*1.8+32,presion_saturacion:est,presion_vapor:ev,
    depresion:u==='c'?tc-td:(tc-td)*1.8,modo:modo};
  o.rocio=u==='c'?o.rocio_c:o.rocio_f;o.principal=modo==='rocio'?o.rocio:hr;
  return o;
}
function calcular(e){var d=detalle(e);return d.error?null:d.principal;}
