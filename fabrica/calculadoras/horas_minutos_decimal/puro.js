/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/horas_minutos_decimal.py.
   1 h = 60 min = 3600 s. Modo «a_decimal»: horas + minutos/60. Modo «a_horas»: segundos totales = redondeo de decimal·3600. */
function vacio(x){return x===''||x===null||x===undefined;}
function num(x,mn,mx,entero){
  if(vacio(x))return 0;
  if(typeof x==='boolean')return NaN;
  var n=Number(x);
  if(!(n>=mn&&n<=mx))return NaN;
  if(entero&&Math.floor(n)!==n)return NaN;
  return n;
}
function detalle(e){
  var h,m,dec,tot,mt;
  if(e.modo==='a_decimal'){
    h=num(e.horas,0,9999,true);if(isNaN(h))return {error:'horas'};
    m=num(e.minutos,0,59,true);if(isNaN(m))return {error:'minutos'};
    dec=h+m/60;tot=h*3600+m*60;mt=h*60+m;
  }else if(e.modo==='a_horas'){
    dec=num(e.decimal,0,9999,false);if(isNaN(dec))return {error:'decimal'};
    tot=Math.floor(dec*3600+0.5);h=Math.floor(tot/3600);m=Math.floor((tot%3600)/60);mt=tot/60;
  }else return {error:'modo'};
  return {decimal:dec,decimal_2:Math.floor(dec*100+0.5)/100,horas:h,minutos:m,segundos:tot%60,minutos_totales:mt,segundos_totales:tot,
    fraccion:((m*60)+tot%60)/3600};
}
function calcular(e){var d=detalle(e);return d.error?null:d.minutos_totales;}
