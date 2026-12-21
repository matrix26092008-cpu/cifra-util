/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/multa_exceso_velocidad.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var LIMITES=[20,30,40,50,60,70,80,90,100,110,120,130];
var TOPES={20:[40,50,60,70],30:[50,60,70,80],40:[60,70,80,90],50:[70,80,90,100],60:[90,110,120,130],70:[100,120,130,140],80:[110,130,140,150],90:[120,140,150,160],100:[130,150,160,170],110:[140,160,170,180],120:[150,170,180,190],130:[150,170,180,190]};
var SANCIONES=[[100,0,'grave'],[300,2,'grave'],[400,4,'grave'],[500,6,'grave'],[600,6,'muy_grave']];
function tramos(limite){
  var t=TOPES[limite],s=[],desde=limite+1;
  for(var i=0;i<5;i++){var hasta=i<4?t[i]:null;s.push({desde:desde,hasta:hasta,multa:SANCIONES[i][0],puntos:SANCIONES[i][1],calificacion:SANCIONES[i][2]});if(hasta!==null)desde=hasta+1;}
  return s;
}
function margenDgt(v){return v<=100?7:Math.ceil(v*7/100-1e-9);}
function sancion(limite,c){
  if(c<=limite)return null;
  var ts=tramos(limite);
  for(var i=0;i<ts.length;i++){if(c>=ts[i].desde&&(ts[i].hasta===null||c<=ts[i].hasta))return ts[i];}
  return null;
}
function detalle(e){
  var limite=num(e.limite),v=num(e.velocidad),mg=(e.margen===undefined||e.margen==='')?1:Number(e.margen);
  if(LIMITES.indexOf(limite)<0)return {error:'limite'};
  if(!(v>=1&&v<=300&&v===Math.floor(v)))return {error:'velocidad'};
  if(mg!==0&&mg!==1)return {error:'margen'};
  var m=mg===1?margenDgt(v):0,c=v-m,s=sancion(limite,c),min=0;
  for(var x=limite+1;x<400;x++){if(x-(mg===1?margenDgt(x):0)>limite){min=x;break;}}
  return {margen_kmh:m,velocidad_corregida:c,exceso:c-limite,minima_sancionable:min,
    multa:s?s.multa:0,multa_pronto_pago:s?s.multa/2:0,puntos:s?s.puntos:0,muy_grave:(s&&s.calificacion==='muy_grave')?1:0,
    sancionado:s?1:0,desde:s?s.desde:0,hasta:s?(s.hasta===null?0:s.hasta):0,tramos:tramos(limite)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.multa;}
