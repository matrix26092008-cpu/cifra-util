/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/edad_exacta.py */
function parseFechaEd(t){
  var m=typeof t==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(t):null;
  if(!m)return null;
  var a=+m[1],mes=+m[2],d=+m[3],ms=Date.UTC(a,mes-1,d),o=new Date(ms);
  if(o.getUTCFullYear()!==a||o.getUTCMonth()!==mes-1||o.getUTCDate()!==d)return null;
  if(ms<Date.UTC(1900,0,1)||ms>Date.UTC(2100,11,31))return null;
  return ms;
}
function masMeses(ms,n){
  var o=new Date(ms),t=o.getUTCFullYear()*12+o.getUTCMonth()+n,a=Math.floor(t/12),m=t-a*12;
  var ult=new Date(Date.UTC(a,m+1,0)).getUTCDate();
  return Date.UTC(a,m,Math.min(o.getUTCDate(),ult));
}
function detalle(e){
  var DIA=86400000,nac=parseFechaEd(e.fecha_nacimiento);
  if(nac===null)return {error:'fecha_nacimiento'};
  var ref=parseFechaEd(e.fecha_referencia);
  if(ref===null)return {error:'fecha_referencia'};
  if(ref<nac)return {error:'fecha_referencia'};
  var a=new Date(nac),b=new Date(ref);
  var total=(b.getUTCFullYear()-a.getUTCFullYear())*12+b.getUTCMonth()-a.getUTCMonth();
  if(masMeses(nac,total)>ref)total-=1;
  var anios=Math.floor(total/12),meses=total-anios*12;
  var dias=Math.round((ref-masMeses(nac,total))/DIA);
  var ultimo=masMeses(nac,anios*12),proximo=masMeses(nac,(anios+1)*12);
  var dt=Math.round((ref-nac)/DIA);
  return {anios:anios,meses:meses,dias:dias,dias_totales:dt,dias_en_este_anio:Math.round((ref-ultimo)/DIA),
    dias_hasta_cumple:Math.round((proximo-ref)/DIA),semanas_totales:Math.floor(dt/7),meses_totales:total};
}
function calcular(e){var d=detalle(e);return d.error?null:d.anios;}
