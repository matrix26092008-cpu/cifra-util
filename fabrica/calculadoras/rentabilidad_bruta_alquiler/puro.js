/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/rentabilidad_bruta_alquiler.py.
   Rentabilidad bruta = alquiler anual / precio (Banco de España, Documento Ocasional 2432). Errores: código = nombre del campo. */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(x);}
var VARIACIONES=[-20,-10,0,10,20];
function detalle(e){
  var a=num(e.alquiler_mensual),p=num(e.precio);
  if(!(a>0&&a<=1e6))return {error:'alquiler_mensual'};
  if(!(p>0&&p<=1e9))return {error:'precio'};
  var anual=a*12;
  return {alquiler_anual:anual,rentabilidad_bruta:anual/p*100,anios_igualar_precio:p/anual,
    escenarios:VARIACIONES.map(function(v){var q=p*(1+v/100);return {variacion:v,precio:q,rentabilidad:anual/q*100};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.rentabilidad_bruta;}
