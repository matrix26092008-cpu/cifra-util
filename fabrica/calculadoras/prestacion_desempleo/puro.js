/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/prestacion_desempleo.py.
   Art. 270 LGSS (BOE-A-2015-11724): 70 % los 180 primeros días, 60 % desde el 181; topes sobre el IPREM mensual + 1/6.
   IPREM 2026: 600 €/mes (DA 90.ª Ley 31/2022, prorrogada). Meses de 30 días, como el SEPE. */
var IPREM_MENSUAL=600;
function r2(x){return Math.round(x*100)/100;}
function numParo(v,lo,hi){if(v===''||v===null||v===undefined)return null;var f=Number(v);if(!isFinite(f)||f<lo||f>hi)return null;return f;}
function detalle(e){
  var br=numParo(e.base_reguladora_diaria,0.01,500);if(br===null)return {error:'base_reguladora_diaria'};
  var h=e.hijos===undefined?0:numParo(e.hijos,0,20);if(h===null||h!==Math.floor(h))return {error:'hijos'};
  var j=e.jornada_pct===undefined?100:numParo(e.jornada_pct,1,100);if(j===null)return {error:'jornada_pct'};
  var ip=IPREM_MENSUAL*7/6*j/100,tmin=ip*(h>=1?1.07:0.80),tmax=ip*(h===0?1.75:h===1?2.00:2.25),men=br*30,r={};
  [['primeros_180',0.70],['desde_181',0.60]].forEach(function(x){
    var b=men*x[1];r[x[0]]=r2(Math.min(Math.max(b,tmin),tmax));r[x[0]+'_tope']=b<tmin?'minimo':b>tmax?'maximo':'';
  });
  r.base_reguladora_mensual=r2(men);r.tope_minimo=r2(tmin);r.tope_maximo=r2(tmax);
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.primeros_180;}
