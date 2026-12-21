/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/diferencia_horaria.py.
   Usa la base de datos de zonas horarias IANA que trae el navegador (Intl.DateTimeFormat con timeZone). */
var ZONAS=['Europe/Madrid','Atlantic/Canary','Europe/London','Europe/Lisbon','Europe/Paris','Europe/Berlin','Europe/Rome','Europe/Athens','Europe/Istanbul','Europe/Moscow','Africa/Cairo','Africa/Lagos','Africa/Johannesburg','Asia/Dubai','Asia/Kolkata','Asia/Kathmandu','Asia/Bangkok','Asia/Shanghai','Asia/Tokyo','Australia/Sydney','Pacific/Auckland','Pacific/Honolulu','America/Anchorage','America/Los_Angeles','America/Denver','America/Phoenix','America/Chicago','America/New_York','America/Toronto','America/St_Johns','America/Mexico_City','America/Bogota','America/Lima','America/Santiago','America/Argentina/Buenos_Aires','America/Sao_Paulo'];
var _fmtZ={};
function desfaseMin(zona,utcMs){
  var f=_fmtZ[zona]||(_fmtZ[zona]=new Intl.DateTimeFormat('en-US',{timeZone:zona,hourCycle:'h23',year:'numeric',month:'numeric',day:'numeric',hour:'numeric',minute:'numeric',second:'numeric'}));
  var p={};f.formatToParts(new Date(utcMs)).forEach(function(x){p[x.type]=+x.value;});
  return Math.round((Date.UTC(p.year,p.month-1,p.day,p.hour,p.minute,p.second)-utcMs)/60000);
}
function dosC(n){return (n<10?'0':'')+n;}
function detalle(e){
  var o=e.origen,d=e.destino,mf=typeof e.fecha==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(e.fecha):null,mh=typeof e.hora==='string'?/^(\d{2}):(\d{2})$/.exec(e.hora):null;
  if(ZONAS.indexOf(o)<0)return {error:'origen'};
  if(ZONAS.indexOf(d)<0)return {error:'destino'};
  if(!mf)return {error:'fecha'};
  var a=+mf[1],mes=+mf[2],dia=+mf[3],ms=Date.UTC(a,mes-1,dia),t=new Date(ms);
  if(t.getUTCFullYear()!==a||t.getUTCMonth()!==mes-1||t.getUTCDate()!==dia||a<2000||a>2050)return {error:'fecha'};
  if(!mh||+mh[1]>23||+mh[2]>59)return {error:'hora'};
  var local=Date.UTC(a,mes-1,dia,+mh[1],+mh[2]),cand=[],vistos={};
  [desfaseMin(o,local-864e5),desfaseMin(o,local+864e5)].forEach(function(off){
    if(vistos[off])return;vistos[off]=1;var u=local-off*60000;if(desfaseMin(o,u)===off)cand.push(u);});
  if(!cand.length)return {error:'hora'};
  cand.sort(function(x,y){return x-y;});
  var u=cand[0],offO=desfaseMin(o,u),offD=desfaseMin(d,u),dl=new Date(u+offD*60000);
  return {
    diferencia_horas:(offD-offO)/60,diferencia_min:offD-offO,desfase_origen_min:offO,desfase_destino_min:offD,
    hora_destino:dosC(dl.getUTCHours())+':'+dosC(dl.getUTCMinutes()),
    fecha_destino:dl.getUTCFullYear()+'-'+dosC(dl.getUTCMonth()+1)+'-'+dosC(dl.getUTCDate()),
    dia_relativo:Math.round((Date.UTC(dl.getUTCFullYear(),dl.getUTCMonth(),dl.getUTCDate())-ms)/864e5),
    ambigua:cand.length>1?1:0
  };
}
function calcular(e){var r=detalle(e);return r.error?null:r.diferencia_horas;}
