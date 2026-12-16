/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/semana_del_anio.py.
   ISO 8601 (NIST FIPS PUB 4-1, cláusula 3.17): la semana empieza en lunes y la semana 1 es la que incluye el primer jueves del año. */
var DIA=86400000;
function vacio(x){return x===''||x===null||x===undefined;}
function parseFecha(t){
  var m=typeof t==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(t):null;
  if(!m)return null;
  var a=+m[1],mes=+m[2],d=+m[3],ms=Date.UTC(a,mes-1,d),o=new Date(ms);
  if(o.getUTCFullYear()!==a||o.getUTCMonth()!==mes-1||o.getUTCDate()!==d)return null;
  if(ms<Date.UTC(1900,0,1)||ms>Date.UTC(2100,11,31))return null;
  return ms;
}
function aTexto(ms){
  var o=new Date(ms),m=o.getUTCMonth()+1,d=o.getUTCDate();
  return o.getUTCFullYear()+'-'+(m<10?'0':'')+m+'-'+(d<10?'0':'')+d;
}
function isoDia(ms){return (new Date(ms).getUTCDay()+6)%7+1;}
function isoSemana(ms){
  var jueves=ms+(4-isoDia(ms))*DIA,a=new Date(jueves).getUTCFullYear(),dia=Math.round((jueves-Date.UTC(a,0,1))/DIA)+1;
  return [a,Math.floor((dia-1)/7)+1];
}
function semanasDelAnio(a){return isoSemana(Date.UTC(a,11,28))[1];}
function entero(x,mn,mx){
  if(typeof x==='string'&&x!=='')x=Number(x);
  return (typeof x==='number'&&x===Math.floor(x)&&x>=mn&&x<=mx)?x:null;
}
function detalle(e){
  var lunes,a,s,dia;
  if(e.modo==='fecha'){
    var d=parseFecha(e.fecha);if(d===null)return {error:'fecha'};
    var r=isoSemana(d);a=r[0];s=r[1];dia=isoDia(d);lunes=d-(dia-1)*DIA;
  }else if(e.modo==='semana'){
    a=entero(e.anio,1900,2100);if(a===null)return {error:'anio'};
    s=entero(e.semana,1,53);if(s===null||s>semanasDelAnio(a))return {error:'semana'};
    var c=Date.UTC(a,0,4);lunes=c-(isoDia(c)-1)*DIA+7*(s-1)*DIA;dia=0;
  }else return {error:'modo'};
  return {semana:s,anio_iso:a,semanas_en_anio:semanasDelAnio(a),dia_semana:dia,lunes:aTexto(lunes),domingo:aTexto(lunes+6*DIA),jueves:aTexto(lunes+3*DIA)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.semana;}
