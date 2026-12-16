/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/edad_jubilacion.py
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
function detalle(e){return edadJub(e);}
function calcular(e){var d=detalle(e);return d.error?null:d.edad_meses_total;}
