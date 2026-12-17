/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/gasto_agua_hogar.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var REF={nacional:128,cantabria:186,castilla_la_mancha:172,asturias:161,castilla_y_leon:161,navarra:153,comunitat_valenciana:151,murcia:141,illes_balears:136,andalucia:130,ceuta_melilla:129,madrid:128,aragon:125,canarias:119,extremadura:118,la_rioja:116,galicia:115,cataluna:100,pais_vasco:79};
function detalle(e){
  var p=num(e.personas),m=num(e.consumo_m3),d=num(e.dias),c=(e.comunidad===undefined||e.comunidad===''||e.comunidad===null)?'nacional':e.comunidad;
  if(!(p>=1&&p<=50&&p===Math.floor(p)))return {error:'personas'};
  if(!(m>0&&m<=100000))return {error:'consumo_m3'};
  if(!(d>=1&&d<=3650&&d===Math.floor(d)))return {error:'dias'};
  if(!REF.hasOwnProperty(c))return {error:'comunidad'};
  var l=m*1000/(p*d),r=REF[c],dif=l-r;
  return {litros_persona_dia:l,referencia:r,diferencia_litros:dif,diferencia_pct:dif/r*100,litros_hogar_dia:m*1000/d,
    m3_anio_hogar:l*p*365/1000,m3_anio_referencia:r*p*365/1000,referencia_nacional:REF.nacional};
}
function calcular(e){var d=detalle(e);return d.error?null:d.litros_persona_dia;}
