/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/fecha_mas_meses_semanas.py.
   Fecha ± meses (de fecha a fecha; si el mes de llegada no tiene ese día, su último día) y después ± semanas·7 + días. */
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
function cantidad(x,max){
  if(vacio(x))return 0;
  if(typeof x==='boolean')return NaN;
  var n=Number(x);
  if(!(Math.floor(n)===n)||n<0||n>max)return NaN;
  return n;
}
function detalle(e){
  var DIA=86400000;
  if(e.operacion!=='sumar'&&e.operacion!=='restar')return {error:'operacion'};
  var ini=parseFecha(e.fecha_inicio);
  if(ini===null)return {error:'fecha_inicio'};
  var nm=cantidad(e.meses,1200);if(isNaN(nm))return {error:'meses'};
  var ns=cantidad(e.semanas,5200);if(isNaN(ns))return {error:'semanas'};
  var nd=cantidad(e.dias,36500);if(isNaN(nd))return {error:'dias'};
  var signo=e.operacion==='sumar'?1:-1,o=new Date(ini);
  var total=o.getUTCFullYear()*12+o.getUTCMonth()+signo*nm,anio=Math.floor(total/12),mes=total-anio*12;
  if(anio<1900||anio>2100)return {error:'meses'};
  var ultimo=new Date(Date.UTC(anio,mes+1,0)).getUTCDate(),dia=o.getUTCDate(),ajustado=dia>ultimo;
  var tras=Date.UTC(anio,mes,Math.min(dia,ultimo)),fin=tras+signo*(7*ns+nd)*DIA;
  if(fin<Date.UTC(1900,0,1)||fin>Date.UTC(2100,11,31))return {error:'dias'};
  var dt=Math.abs(Math.round((fin-ini)/DIA));
  return {dias:dt,semanas:Math.floor(dt/7),dias_resto:dt%7,ajustado:ajustado?1:0,sentido:dt?signo:0,
    fecha_inicio:aTexto(ini),fecha_fin:aTexto(fin),fecha_tras_meses:aTexto(tras),
    dia_semana_inicio:isoDia(ini),dia_semana_fin:isoDia(fin)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.dias;}
