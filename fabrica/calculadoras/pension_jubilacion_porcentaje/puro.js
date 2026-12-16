/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/pension_jubilacion_porcentaje.py (y edad_jubilacion.py)
   Art. 205.1.a) y disposición transitoria 7.ª LGSS (BOE-A-2015-11724); cómputo de fecha a fecha (Seguridad Social). */
var CUADRO_DT7={2013:[423,781],2014:[426,782],2015:[429,783],2016:[432,784],2017:[435,785],2018:[438,786],2019:[441,788],
  2020:[444,790],2021:[447,792],2022:[450,794],2023:[453,796],2024:[456,798],2025:[459,800],2026:[459,802],2027:[462,804]};
function fechaJub(t){
  var m=typeof t==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(t):null;
  if(!m)return null;
  var a=+m[1],mes=+m[2],d=+m[3],ms=Date.UTC(a,mes-1,d),o=new Date(ms);
  if(o.getUTCFullYear()!==a||o.getUTCMonth()!==mes-1||o.getUTCDate()!==d)return null;
  if(ms<Date.UTC(1948,0,1)||ms>Date.UTC(2010,11,31))return null;
  return ms;
}
function masMesesJub(ms,n){
  var o=new Date(ms),t=o.getUTCFullYear()*12+o.getUTCMonth()+n,a=Math.floor(t/12),m=t-a*12;
  var ult=new Date(Date.UTC(a,m+1,0)).getUTCDate();
  return Date.UTC(a,m,Math.min(o.getUTCDate(),ult));
}
function enteroJub(v,lo,hi){if(v===''||v===null||v===undefined)return null;var f=Number(v);if(!isFinite(f)||f!==Math.floor(f)||f<lo||f>hi)return null;return f;}
function isoJub(ms){var o=new Date(ms),m=o.getUTCMonth()+1,d=o.getUTCDate();return o.getUTCFullYear()+'-'+(m<10?'0':'')+m+'-'+(d<10?'0':'')+d;}
function edadJub(e){
  var nac=fechaJub(e.fecha_nacimiento);if(nac===null)return {error:'fecha_nacimiento'};
  var a=enteroJub(e.anios_cotizados,0,60);if(a===null)return {error:'anios_cotizados'};
  var mc=(e.meses_cotizados===undefined||e.meses_cotizados==='')?0:enteroJub(e.meses_cotizados,0,11);if(mc===null)return {error:'meses_cotizados'};
  var cot=a*12+mc,anio,ed,f;
  for(anio=2013;anio<=2027;anio++){
    var fila=CUADRO_DT7[anio];ed=cot>=fila[0]?780:fila[1];f=masMesesJub(nac,ed);
    var y=new Date(f).getUTCFullYear();
    if(y===anio||(anio===2027&&y>=2027))break;
  }
  var u=CUADRO_DT7[anio][0];
  return {edad_meses_total:ed,edad_anios:Math.floor(ed/12),edad_meses:ed%12,fecha_jubilacion:isoJub(f),anio_jubilacion:new Date(f).getUTCFullYear(),
    fila_cuadro:anio===2027?'a partir de 2027':String(anio),cotizacion_para_65_meses:u,cotizacion_para_65_anios:Math.floor(u/12),
    cotizacion_para_65_meses_resto:u%12,jubila_a_los_65:ed===780,meses_cotizados_total:cot,llega_al_minimo_15_anios:cot>=180};
}
/* Art. 210.1 y DT 9.ª LGSS: porcentaje por meses cotizados según el año; art. 57 + RDL 3/2026 art. 1: límite 2026. */
var PENSION_MAXIMA_2026=3359.60,PAGAS=14;
var TRAMOS_DT9=[[2013,2019,[[163,21],[83,19]]],[2020,2022,[[106,21],[146,19]]],[2023,2026,[[49,21],[209,19]]],[2027,9999,[[248,19],[16,18]]]];
function tramoDT9(anio){for(var i=0;i<TRAMOS_DT9.length;i++)if(TRAMOS_DT9[i][0]<=anio&&anio<=TRAMOS_DT9[i][1])return TRAMOS_DT9[i];return null;}
function porcentajePension(cot,anio){
  if(cot<180)return 0;
  var extra=cot-180,t=tramoDT9(anio)[2],cent=5000;
  for(var i=0;i<t.length;i++){var u=Math.min(extra,t[i][0]);cent+=u*t[i][1];extra-=u;}
  return Math.min(cent,10000)/100;
}
function r2(x){return Math.round(x*100+(x>=0?1e-9:-1e-9))/100;}
function detalle(e){
  var b=e.base_reguladora;
  if(b===''||b===null||b===undefined)return {error:'base_reguladora'};
  var br=Number(b);if(!isFinite(br)||br<=0||br>100000)return {error:'base_reguladora'};
  var d=edadJub(e);if(d.error)return d;
  var cot=d.meses_cotizados_total,anio=d.anio_jubilacion,pct=porcentajePension(cot,anio),t=tramoDT9(anio);
  var sin=r2(br*pct/100),con=Math.min(sin,PENSION_MAXIMA_2026);
  d.porcentaje=pct;d.tramo_porcentajes=t[1]<9999?t[0]+'-'+t[1]:t[0]+' en adelante';
  d.meses_para_100=180+t[2][0][0]+t[2][1][0];d.sin_derecho=cot<180;d.pension_sin_tope=sin;
  d.pension_maxima=PENSION_MAXIMA_2026;d.tope_aplicado=sin>PENSION_MAXIMA_2026;
  d.pension_mensual=r2(con);d.pension_anual=r2(con*PAGAS);d.base_reguladora=br;
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.pension_mensual;}
