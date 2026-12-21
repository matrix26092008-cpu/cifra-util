/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ahorro_cambio_tarifa_luz.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var p=num(e.potencia),c=num(e.consumo_anual),ppa=num(e.precio_potencia_actual),pea=num(e.precio_energia_actual),
      ppn=num(e.precio_potencia_nueva),pen=num(e.precio_energia_nueva);
  var pz=(e.penalizacion===undefined||e.penalizacion===null||e.penalizacion==='')?0:num(e.penalizacion);
  if(!(p>=0.1&&p<=50))return {error:'potencia'};
  if(!(c>=0&&c<=1e6))return {error:'consumo_anual'};
  if(!(ppa>=0&&ppa<=5))return {error:'precio_potencia_actual'};
  if(!(pea>=0&&pea<=5))return {error:'precio_energia_actual'};
  if(!(ppn>=0&&ppn<=5))return {error:'precio_potencia_nueva'};
  if(!(pen>=0&&pen<=5))return {error:'precio_energia_nueva'};
  if(!(pz>=0&&pz<=1e5))return {error:'penalizacion'};
  var pa=p*ppa*365,ea=c*pea,pn=p*ppn*365,en=c*pen,act=pa+ea,nue=pn+en,ah=act-nue,meses;
  if(pz===0)meses=0;else if(ah>0)meses=pz/(ah/12);else meses=null;
  return {ahorro_anual:ah,ahorro_mensual:ah/12,coste_actual:act,coste_nuevo:nue,potencia_actual:pa,energia_actual:ea,
    potencia_nueva:pn,energia_nueva:en,ahorro_porcentaje:act>0?ah/act*100:0,ahorro_primer_anio_neto:ah-pz,meses_recuperar_penalizacion:meses};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ahorro_anual;}
