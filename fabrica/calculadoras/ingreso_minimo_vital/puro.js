/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ingreso_minimo_vital.py.
   Art. 13 Ley 19/2021 (BOE-A-2021-21007); pensión no contributiva 2026: 8.803,20 €/año (RDL 3/2026 y RD 241/2026). */
var PNC_ANUAL_2026=8803.20;
function r2(x){return Math.round(x*100)/100;}
function entImv(v,lo,hi){if(v===''||v===null||v===undefined)return null;var f=Number(v);if(!isFinite(f)||f!==Math.floor(f)||f<lo||f>hi)return null;return f;}
function siNo(v){return v===true||v==='true'||v===1||v==='1'||v==='si';}
function detalle(e){
  var a=entImv(e.adultos,1,10);if(a===null)return {error:'adultos'};
  var m=(e.menores===undefined)?0:entImv(e.menores,0,15);if(m===null)return {error:'menores'};
  var mono=siNo(e.monoparental);if(mono&&(a!==1||m<1))return {error:'monoparental'};
  var ing=e.ingresos_anuales;ing=(ing===''||ing===null||ing===undefined)?0:Number(ing);
  if(!isFinite(ing)||ing<0||ing>1000000)return {error:'ingresos_anuales'};
  var ind=PNC_ANUAL_2026/12,f=Math.min(1+0.3*(a+m-1),2.2);
  var rg=r2(ind*f+(mono?0.22*ind:0)+(siNo(e.discapacidad65)?0.22*ind:0)),dif=r2(rg-ing/12),c=dif>=10?dif:0;
  return {renta_garantizada:rg,renta_individual:r2(ind),factor_pct:Math.round(f*100),ingresos_mensuales:r2(ing/12),
    cuantia_mensual:c,cuantia_anual:r2(c*12),sin_derecho_por_ingresos:dif<10};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cuantia_mensual;}
