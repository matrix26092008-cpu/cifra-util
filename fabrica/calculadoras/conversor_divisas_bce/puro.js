/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/conversor_divisas_bce.py. Usa la variable global DATOS:
   {ultimo:"AAAA-MM-DD", monedas:["AUD",...], fechas:[fechas con tipos publicados, en orden], v:[[unidades de cada divisa por 1 EUR, en el orden de «monedas»] por fecha]}
   (tipos de cambio de referencia del euro del Banco Central Europeo; el euro vale 1 y no está en la lista). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function indiceFecha(f){return DATOS.fechas.indexOf(f);}
function tipoDe(div,k){
  if(div==='EUR')return 1;
  var j=DATOS.monedas.indexOf(div);
  return j<0?null:DATOS.v[k][j];
}
function esDivisa(c){return c==='EUR'||DATOS.monedas.indexOf(c)>=0;}
function detalle(e){
  var m=num(e.importe);
  if(!(m>0&&m<=1e12))return {error:'importe'};
  if(typeof e.de!=='string'||!esDivisa(e.de))return {error:'de'};
  if(typeof e.a!=='string'||!esDivisa(e.a))return {error:'a'};
  var f=(e.fecha===undefined||e.fecha===null||e.fecha==='')?DATOS.ultimo:e.fecha;
  var k=(typeof f==='string'&&/^\d{4}-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$/.test(f))?indiceFecha(f):-1;
  if(k<0)return {error:'fecha'};
  var td=tipoDe(e.de,k),ta=tipoDe(e.a,k),eur=m/td;
  return {resultado:eur*ta,importe_eur:eur,tipo:ta/td,tipo_inverso:td/ta,tipo_de:td,tipo_a:ta,fecha:f};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
/* Evolución del tipo de «de» a «a» en todas las fechas del fichero: [{fecha, tipo}] */
function serieTipo(de,a){
  return DATOS.fechas.map(function(f,k){return {fecha:f,tipo:tipoDe(a,k)/tipoDe(de,k)};});
}
