/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/dias_habiles_entre_fechas.py.
   Días hábiles = lunes a viernes menos los festivos nacionales de los calendarios laborales 2026 (BOE-A-2025-21667) y 2027 (BOE-A-2026-21254),
   solo las fiestas que figuran en las 19 columnas del anexo, más los festivos que añada el usuario. */
function vacio(x){return x===''||x===null||x===undefined;}
var FESTIVOS_NACIONALES=['2026-01-01','2026-01-06','2026-04-03','2026-05-01','2026-08-15','2026-10-12','2026-12-08','2026-12-25',
  '2027-01-01','2027-01-06','2027-03-26','2027-05-01','2027-10-12','2027-11-01','2027-12-06','2027-12-08','2027-12-25'];
function parseFecha(t){
  var m=typeof t==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(t):null;
  if(!m)return null;
  var a=+m[1],mes=+m[2],d=+m[3],ms=Date.UTC(a,mes-1,d),o=new Date(ms);
  if(o.getUTCFullYear()!==a||o.getUTCMonth()!==mes-1||o.getUTCDate()!==d)return null;
  if(ms<Date.UTC(2026,0,1)||ms>Date.UTC(2027,11,31))return null;
  return ms;
}
function aTexto(ms){
  var o=new Date(ms),m=o.getUTCMonth()+1,d=o.getUTCDate();
  return o.getUTCFullYear()+'-'+(m<10?'0':'')+m+'-'+(d<10?'0':'')+d;
}
function marca(v){if(vacio(v))return 1;var n=Number(v);return (n===0||n===1)&&typeof v!=='boolean'?n:null;}
function extrasDe(v){
  var out={},items;
  if(vacio(v))return out;
  items=typeof v==='string'?v.split(/[\s,;]+/).filter(function(t){return t!=='';}):v;
  if(!Array.isArray(items)||items.length>400)return null;
  for(var i=0;i<items.length;i++){var ms=parseFecha(items[i]);if(ms===null)return null;out[ms]=1;}
  return out;
}
function detalle(e){
  var DIA=86400000,a=parseFecha(e.fecha_inicio),b=parseFecha(e.fecha_fin);
  if(a===null)return {error:'fecha_inicio'};
  if(b===null)return {error:'fecha_fin'};
  var ii=marca(e.incluir_inicio),ifin=marca(e.incluir_fin);
  if(ii===null)return {error:'incluir_inicio'};
  if(ifin===null)return {error:'incluir_fin'};
  var extras=extrasDe(e.festivos_extra);
  if(extras===null)return {error:'festivos_extra'};
  var nac={};FESTIVOS_NACIONALES.forEach(function(t){nac[parseFecha(t)]=1;});
  var sentido=a===b?0:(a<b?1:-1),t;
  if(a>b){t=a;a=b;b=t;t=ii;ii=ifin;ifin=t;}
  var habiles=0,naturales=0,finde=0,fest=0,ext=0,meses=[],clave,ult=null;
  for(var d=a;d<=b;d+=DIA){
    if((d===a&&!ii)||(d===b&&!ifin))continue;
    naturales++;
    clave=aTexto(d).slice(0,7);
    if(ult===null||meses[ult][0]!==clave){meses.push([clave,0]);ult=meses.length-1;}
    var dow=new Date(d).getUTCDay();
    if(dow===0||dow===6)finde++;
    else if(nac[d])fest++;
    else if(extras[d])ext++;
    else{habiles++;meses[ult][1]++;}
  }
  return {habiles:habiles,naturales:naturales,fines_semana:finde,festivos:fest,extras:ext,sentido:sentido,
    fecha_inicio:aTexto(a),fecha_fin:aTexto(b),meses:meses};
}
function calcular(e){var d=detalle(e);return d.error?null:d.habiles;}
