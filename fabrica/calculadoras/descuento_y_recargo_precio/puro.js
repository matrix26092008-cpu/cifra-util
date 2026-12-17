/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/descuento_y_recargo_precio.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function vacio(x){return x===''||x===null||x===undefined;}
function detalle(e){
  var pi=num(e.precio_inicial);
  if(!(pi>0&&pi<=1e9))return {error:'precio_inicial'};
  var precio=pi,suma=0,pasos=[],i,t,p,s,antes;
  for(i=1;i<=4;i++){
    p=e['porcentaje_'+i];if(vacio(p))continue;
    t=vacio(e['tipo_'+i])?'descuento':e['tipo_'+i];p=num(p);
    if(t!=='descuento'&&t!=='recargo')return {error:'tipo_'+i};
    if(!(p>=0&&p<=(t==='descuento'?100:1000)))return {error:'porcentaje_'+i};
    s=t==='descuento'?-1:1;antes=precio;precio=antes*(1+s*p/100);suma+=s*p;
    pasos.push({paso:i,tipo:t,porcentaje:p,base:antes,importe:precio-antes,precio:precio});
  }
  if(!pasos.length)return {error:'porcentaje_1'};
  return {precio_final:precio,diferencia:precio-pi,variacion_pct:(precio/pi-1)*100,suma_porcentajes:suma,precio_si_se_suman:pi*(1+suma/100),pasos:pasos};
}
function calcular(e){var d=detalle(e);return d.error?null:d.precio_final;}
