/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/horas_extra.py.
   Estatuto de los Trabajadores, art. 35: máximo de 80 horas extraordinarias al año, reducido en proporción si la jornada es inferior a la general. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function vacio(x){return x===''||x===null||x===undefined;}
function detalle(e){
  var j=num(e.jornada_semanal),c=num(e.jornada_completa),s=num(e.semanas),h=num(e.horas_trabajadas),p=vacio(e.horas_extra_previas)?0:num(e.horas_extra_previas);
  if(!(j>0&&j<=40))return {error:'jornada_semanal'};
  if(!(c>=j&&c<=40))return {error:'jornada_completa'};
  if(!(s>=1&&s<=53&&s===Math.floor(s)))return {error:'semanas'};
  if(!(h>=0&&h<=168*s))return {error:'horas_trabajadas'};
  if(!(p>=0&&p<=1000))return {error:'horas_extra_previas'};
  var ord=j*s,ex=Math.max(0,h-ord),lim=80*j/c,ac=p+ex;
  return {ordinarias:ord,extras:ex,faltan:Math.max(0,ord-h),limite_anual:lim,acumuladas:ac,restantes:lim-ac,supera_limite:ac>lim};
}
function calcular(e){var d=detalle(e);return d.error?null:d.extras;}
