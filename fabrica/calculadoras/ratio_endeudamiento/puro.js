/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ratio_endeudamiento.py. */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function cero(x){return (x===''||x===null||x===undefined)?0:Number(x);}
function detalle(e){
  var ingresos=num(e.ingresos),h=cero(e.hipoteca),p=cero(e.prestamos),t=cero(e.tarjetas),LIM=40;
  if(!(ingresos>0))return {error:'ingresos'};
  if(!(h>=0))return {error:'hipoteca'};
  if(!(p>=0))return {error:'prestamos'};
  if(!(t>=0))return {error:'tarjetas'};
  var deuda=h+p+t,ratio=deuda/ingresos*100;
  return {ratio:ratio,cuotas_totales:deuda,libre:ingresos-deuda,libre_pct:100-ratio,limite_bde:LIM,margen_hasta_limite:ingresos*LIM/100-deuda,supera_limite:deuda*100>LIM*ingresos};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ratio;}
