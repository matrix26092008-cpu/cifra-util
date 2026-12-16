/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/euribor_revision_hipoteca.py. Usa la variable global DATOS:
   {primero:"AAAA-MM", ultimo:"AAAA-MM", v:[Euríbor a 12 meses, media mensual en %, consecutivos]} (Banco de España). */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(x);}
function ordinal(p){
  if(typeof p!=='string'||!/^\d{4}-(0[1-9]|1[0-2])$/.test(p))return null;
  return parseInt(p.slice(0,4),10)*12+parseInt(p.slice(5),10)-1;
}
function euriborDe(p){
  var o=ordinal(p),o0=ordinal(DATOS.primero);
  if(o===null)return null;
  var k=o-o0;
  if(k<0||k>=DATOS.v.length)return null;
  return DATOS.v[k];
}
function cuotaFrancesa(c,tipo,n){
  var i=tipo/100/12;
  if(Math.abs(i)<1e-12)return c/n;
  return c*i/(1-Math.pow(1+i,-n));
}
function detalle(e){
  var c=num(e.capital_pendiente),a=num(e.anios_restantes),d=num(e.diferencial);
  if(!(c>0&&c<=1e8))return {error:'capital_pendiente'};
  if(!(a>=1/12&&a<=50))return {error:'anios_restantes'};
  if(!(d>=-5&&d<=15))return {error:'diferencial'};
  var eur=euriborDe(e.mes_referencia);
  if(eur===null)return {error:'mes_referencia'};
  var act=null;
  if(!(e.cuota_actual===''||e.cuota_actual===null||e.cuota_actual===undefined)){
    act=num(e.cuota_actual);
    if(!(act>=0&&act<=1e7))return {error:'cuota_actual'};
  }
  var tipo=eur+d,n=Math.max(1,Math.round(a*12)),cuota=cuotaFrancesa(c,tipo,n);
  var r={euribor:eur,tipo:tipo,meses:n,nueva_cuota:cuota,total_a_pagar:cuota*n,intereses_totales:cuota*n-c,
    cuota_euribor_menos_1:cuotaFrancesa(c,tipo-1,n),cuota_euribor_mas_1:cuotaFrancesa(c,tipo+1,n)};
  if(act){r.cuota_actual=act;r.diferencia_mensual=cuota-act;r.diferencia_anual=(cuota-act)*12;}
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.nueva_cuota;}
