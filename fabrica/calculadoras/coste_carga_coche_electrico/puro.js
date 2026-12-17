/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coste_carga_coche_electrico.py.
   kWh de la red = km/100 × consumo × (1 + pérdidas/100); coste = kWh × precio del kWh (IDAE, Guía Práctica de la Energía). */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(String(x).replace(',','.'));}
function detalle(e){
  var k=num(e.km),c=num(e.consumo_kwh_100km),p=num(e.precio_kwh),pe=(e.perdidas_pct===''||e.perdidas_pct===null||e.perdidas_pct===undefined)?0:num(e.perdidas_pct);
  if(!(k>=0&&k<=1000000))return {error:'km'};
  if(!(c>0&&c<=100))return {error:'consumo_kwh_100km'};
  if(!(p>=0&&p<=10))return {error:'precio_kwh'};
  if(!(pe>=0&&pe<=100))return {error:'perdidas_pct'};
  var k100=c*(1+pe/100),kwh=k/100*k100;
  return {kwh:kwh,coste:kwh*p,kwh_100km:k100,coste_100km:k100*p,coste_km:k100*p/100,kwh_bateria:k/100*c};
}
function calcular(e){var d=detalle(e);return d.error?null:d.coste;}
