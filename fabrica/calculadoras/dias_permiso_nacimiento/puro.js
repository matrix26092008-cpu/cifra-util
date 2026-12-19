/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/dias_permiso_nacimiento.py */
function vacio(x){return x===''||x===null||x===undefined;}
function parseFecha(t){
  var m=typeof t==='string'?/^(\d{4})-(\d{2})-(\d{2})$/.exec(t):null;
  if(!m)return null;
  var a=+m[1],mes=+m[2],d=+m[3],ms=Date.UTC(a,mes-1,d),o=new Date(ms);
  if(o.getUTCFullYear()!==a||o.getUTCMonth()!==mes-1||o.getUTCDate()!==d)return null;
  if(ms<Date.UTC(2000,0,1)||ms>Date.UTC(2090,11,31))return null;
  return ms;
}
function z(n){return (n<10?'0':'')+n;}
function aTexto(ms){var o=new Date(ms);return o.getUTCFullYear()+'-'+z(o.getUTCMonth()+1)+'-'+z(o.getUTCDate());}
function masAnios(ms,k){
  var o=new Date(ms),a=o.getUTCFullYear()+k,m=o.getUTCMonth(),ult=new Date(Date.UTC(a,m+1,0)).getUTCDate();
  return Date.UTC(a,m,Math.min(o.getUTCDate(),ult));
}
function entero(x,lo,hi,def){
  if(vacio(x)&&def!==undefined)x=def;
  var v=vacio(x)?NaN:Number(x);
  return (v===Math.floor(v)&&v>=lo&&v<=hi)?v:null;
}
function detalle(e){
  var nac=parseFecha(e.fecha_nacimiento);if(nac===null)return {error:'fecha_nacimiento'};
  var mono=entero(e.monoparental,0,1,0);if(mono===null)return {error:'monoparental'};
  var n=entero(e.hijos,1,10,1);if(n===null)return {error:'hijos'};
  var disc=entero(e.discapacidad,0,1,0);if(disc===null)return {error:'discapacidad'};
  var f=mono?2:1,ob=6,vol=11*f,h8=3*f,ampl=(disc+n-1)*f,total=ob+vol+h8+ampl;
  return {semanas_obligatorias:ob,semanas_hasta_12_meses:vol,semanas_hasta_8_anios:h8,semanas_ampliacion:ampl,
    semanas_por_persona:total,dias_por_persona:total*7,semanas_familia:mono?total:2*total,
    fecha_nacimiento:aTexto(nac),fin_obligatorias:aTexto(nac+42*86400000),
    limite_12_meses:aTexto(masAnios(nac,1)),limite_8_anios:aTexto(masAnios(nac,8))};
}
function calcular(e){var d=detalle(e);return d.error?null:d.semanas_por_persona;}
