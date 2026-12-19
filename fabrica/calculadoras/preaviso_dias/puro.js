/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/preaviso_dias.py
   (Estatuto de los Trabajadores: art. 49.1.c, 49.1.d y 53.1.c; fecha de extinción = fecha de comunicación + días de preaviso). */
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
  var DIA=86400000,s=e.supuesto,se=e.sentido;
  if(s!=='temporal'&&s!=='objetivo'&&s!=='dimision')return {error:'supuesto'};
  if(se!=='efectos'&&se!=='comunicacion')return {error:'sentido'};
  var f=parseFecha(e.fecha);
  if(f===null)return {error:'fecha'};
  var dias,horas=0;
  if(s==='objetivo'){dias=15;horas=6;}
  else if(s==='temporal'){
    var m=vacio(e.mas_de_un_ano)?1:e.mas_de_un_ano;
    if(typeof m==='boolean'||(m!==0&&m!==1&&m!=='0'&&m!=='1'))return {error:'mas_de_un_ano'};
    dias=Number(m)===1?15:0;
  }else{
    var n=vacio(e.dias_convenio)?NaN:Number(e.dias_convenio);
    if(typeof e.dias_convenio==='boolean'||Math.floor(n)!==n||n<0||n>90)return {error:'dias_convenio'};
    dias=n;
  }
  var com=se==='efectos'?f-dias*DIA:f,efe=se==='efectos'?f:f+dias*DIA;
  if(com<Date.UTC(1900,0,1)||efe>Date.UTC(2100,11,31))return {error:'fecha'};
  return {dias:dias,obligatorio:dias>0,horas_licencia_semana:horas,fecha_comunicacion:aTexto(com),fecha_efectos:aTexto(efe),
    dia_semana_comunicacion:isoDia(com),dia_semana_efectos:isoDia(efe)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.dias;}
