/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/alcohol_unidades.py.
   1 UBE = 10 g de alcohol puro (Ministerio de Sanidad). Gramos = ml × % vol / 100 × 0,789 g/ml (densidad del etanol). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var DENSIDAD_ETANOL=0.789,GRAMOS_UBE=10,LIMITE_DIA_G={hombre:20,mujer:10},EPISODIO_G={hombre:60,mujer:40};
function detalle(e){
  var v=num(e.volumen_ml),g=num(e.graduacion),n=num(e.bebidas),s=e.sexo;
  if(s!=='hombre'&&s!=='mujer')return {error:'sexo'};
  if(!(v>0&&v<=5000))return {error:'volumen_ml'};
  if(!(g>0&&g<=96))return {error:'graduacion'};
  if(!(n>0&&n<=100))return {error:'bebidas'};
  var etanol=v*g/100,gb=etanol*DENSIDAD_ETANOL,gr=gb*n,lim=LIMITE_DIA_G[s],epi=EPISODIO_G[s];
  return {ube:gr/GRAMOS_UBE,ube_bebida:gb/GRAMOS_UBE,gramos:gr,gramos_bebida:gb,etanol_ml:etanol*n,limite_g:lim,limite_ube:lim/GRAMOS_UBE,
    pct_limite:gr/lim*100,supera_limite:gr>lim,episodio_g:epi,supera_episodio:gr>=epi};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ube;}
