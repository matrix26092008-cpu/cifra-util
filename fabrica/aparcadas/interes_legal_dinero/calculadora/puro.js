/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/interes_legal_dinero.py. Usa la variable global DATOS:
   {tipos:{"AAAA":tipo anual en %}} (solo los años con tipo comprobado en el BOE). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function fechaUTC(t){
  if(typeof t!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(t))return null;
  var a=+t.slice(0,4),m=+t.slice(5,7),d=+t.slice(8);
  var x=new Date(Date.UTC(a,m-1,d));x.setUTCFullYear(a);
  if(x.getUTCFullYear()!==a||x.getUTCMonth()!==m-1||x.getUTCDate()!==d)return null;
  return x.getTime();
}
function inicioAnio(a){var x=new Date(Date.UTC(2000,0,1));x.setUTCFullYear(a);return x.getTime();}
var DIA=86400000;
function detalle(e){
  var c=num(e.capital);
  if(!(c>0&&c<=1e12))return {error:'capital'};
  var d=fechaUTC(e.desde),h=fechaUTC(e.hasta);
  if(d===null)return {error:'desde'};
  if(h===null)return {error:'hasta'};
  if(h<d)return {error:'orden'};
  var a0=new Date(d).getUTCFullYear(),a1=new Date(h).getUTCFullYear(),tramos=[],total=0,dias=0;
  for(var a=a0;a<=a1;a++){
    var ini=Math.max(d,inicioAnio(a)),fin=Math.min(h,inicioAnio(a+1)),n=Math.round((fin-ini)/DIA);
    if(n<=0)continue;
    var tipo=DATOS.tipos[String(a)];
    if(tipo===undefined)return {error:'sin_tipo'};
    var base=Math.round((inicioAnio(a+1)-inicioAnio(a))/DIA),i=c*tipo/100*n/base;
    tramos.push({anio:a,dias:n,dias_anio:base,tipo:tipo,intereses:i});total+=i;dias+=n;
  }
  return {intereses:total,total:c+total,dias:dias,tramos:tramos};
}
function calcular(e){var d=detalle(e);return d.error?null:d.intereses;}
