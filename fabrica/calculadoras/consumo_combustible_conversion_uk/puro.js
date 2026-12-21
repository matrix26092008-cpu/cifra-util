/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/consumo_combustible_conversion_uk.py */
var KM_MILLA=1.609344,L_GALON_IMP=4.54609,KML_MPG=KM_MILLA/L_GALON_IMP;
function detalle(e){
  var de=e.de;
  if(de!=='l100'&&de!=='kml'&&de!=='mpg')return {error:'de'};
  var v=(e.valor===''||e.valor===null||e.valor===undefined||typeof e.valor==='boolean')?NaN:Number(e.valor);
  if(!(v>0&&v<=1e6))return {error:'valor'};
  var kml=de==='l100'?100/v:(de==='kml'?v:v*KML_MPG);
  return {l100:100/kml,kml:kml,mpg:kml/KML_MPG};
}
function calcular(e){
  if(e.a!=='l100'&&e.a!=='kml'&&e.a!=='mpg')return null;
  var d=detalle(e);return d.error?null:d[e.a];
}
