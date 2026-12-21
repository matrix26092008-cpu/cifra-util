/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/reduccion_jornada_cuidado.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var j=num(e.jornada_diaria),h=num(e.horas_reducidas),d=num(e.dias_semana),s=num(e.salario_mensual);
  if(!(j>=1&&j<=12))return {error:'jornada_diaria'};
  if(!(d>=1&&d<=7&&d===Math.floor(d)))return {error:'dias_semana'};
  if(!(s>=0&&s<=1000000))return {error:'salario_mensual'};
  var mn=j/8,mx=j/2;
  if(!(h>=mn-1e-9&&h<=mx+1e-9))return {error:'horas_reducidas'};
  var f=h/j,nueva=j-h;
  return {fraccion:f,porcentaje_reduccion:f*100,horas_dia_nueva:nueva,horas_semana_nueva:nueva*d,horas_semana_actual:j*d,
    salario_reducido:s*(1-f),perdida_mensual:s*f,minimo_horas:mn,maximo_horas:mx};
}
function calcular(e){var d=detalle(e);return d.error?null:d.salario_reducido;}
