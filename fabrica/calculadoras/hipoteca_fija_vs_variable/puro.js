/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/hipoteca_fija_vs_variable.py (que reutiliza la cuota francesa de
   hipoteca_cuota_francesa). Errores: código = nombre del campo. */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(x);}
var DESPLAZAMIENTOS=[-1,0,1,2];
function cuotaFrancesa(c,tipo,n){
  var i=tipo/100/12;
  if(i===0)return c/n;
  return c*i/(1-Math.pow(1+i,-n));
}
function detalle(e){
  var c=num(e.capital),a=num(e.anios),tf=num(e.tipo_fijo),eur=num(e.euribor),dif=num(e.diferencial);
  if(!(c>0&&c<=1e8))return {error:'capital'};
  if(!(a>=1&&a<=50))return {error:'anios'};
  if(!(tf>=0&&tf<=30))return {error:'tipo_fijo'};
  if(!(eur>=-2&&eur<=15))return {error:'euribor'};
  if(!(dif>=-5&&dif<=15))return {error:'diferencial'};
  var tv=eur+dif;
  if(tv<0)return {error:'euribor'};
  var n=Math.round(a*12),cf=cuotaFrancesa(c,tf,n),cv=cuotaFrancesa(c,tv,n);
  return {cuota_fija:cf,cuota_variable:cv,tipo_variable:tv,meses:n,diferencia_mensual:cv-cf,diferencia_total:(cv-cf)*n,
    total_fija:cf*n,total_variable:cv*n,intereses_fija:cf*n-c,intereses_variable:cv*n-c,euribor_equilibrio:tf-dif,
    escenarios:DESPLAZAMIENTOS.map(function(d){var t=tv+d;return {desplazamiento:d,tipo:t,cuota:t>=0?cuotaFrancesa(c,t,n):null};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuota_variable;}
