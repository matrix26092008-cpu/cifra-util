/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/dias_entre_fechas.py.
   Días naturales entre dos fechas (CC art. 5: el día inicial se excluye, los días inhábiles cuentan) y fecha + N días. */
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
function detalle(e){
  var DIA=86400000,modo=e.modo;
  if(modo!=='entre'&&modo!=='sumar')return {error:'modo'};
  var ini=parseFecha(e.fecha_inicio);
  if(ini===null)return {error:'fecha_inicio'};
  var inc=vacio(e.incluir_inicio)?0:Number(e.incluir_inicio);
  if(inc!==0&&inc!==1)return {error:'incluir_inicio'};
  var fin,total,sentido;
  if(modo==='entre'){
    fin=parseFecha(e.fecha_fin);
    if(fin===null)return {error:'fecha_fin'};
    var delta=Math.round((fin-ini)/DIA);
    total=Math.abs(delta)+inc;sentido=delta===0?0:(delta>0?1:-1);
  }else{
    var n=vacio(e.dias)?NaN:Number(e.dias);
    if(typeof e.dias==='boolean'||!(Math.floor(n)===n)||n<-36500||n>36500)return {error:'dias'};
    fin=ini+n*DIA;
    if(fin<Date.UTC(1900,0,1)||fin>Date.UTC(2100,11,31))return {error:'dias'};
    total=Math.abs(n);sentido=n===0?0:(n>0?1:-1);
  }
  return {dias:total,semanas:Math.floor(total/7),dias_resto:total%7,sentido:sentido,fecha_inicio:aTexto(ini),fecha_fin:aTexto(fin),
    dia_semana_inicio:isoDia(ini),dia_semana_fin:isoDia(fin)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.dias;}
