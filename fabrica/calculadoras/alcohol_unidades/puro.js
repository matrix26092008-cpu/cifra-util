/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/alcohol_unidades.py.
   1 UBE = 10 g de alcohol puro (Ministerio de Sanidad); parámetro e.region: es (por defecto), us, gb, de. Gramos = ml × % vol / 100 × 0,789 g/ml (densidad del etanol). */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var DENSIDAD_ETANOL=0.789,GRAMOS_UBE=10,LIMITE_DIA_G={hombre:20,mujer:10},EPISODIO_G={hombre:60,mujer:40};
/* Parámetros por país (igual que REGIONES en el módulo Python): es (Sanidad), us (NIAAA/CDC), gb (NHS), de (BIÖG). */
var REGIONES={
  es:{g:10,d:0.789,lim:{hombre:20,mujer:10},epi:{hombre:60,mujer:40},sexo:true},
  us:{g:14,d:0.789,lim:{hombre:28,mujer:14},epi:{hombre:70,mujer:56},sexo:true},
  gb:{g:8,d:0.8,lim:{hombre:112,mujer:112},epi:null,sexo:false},
  de:{g:12,d:0.8,lim:{hombre:24,mujer:24},epi:null,sexo:false}
};
function detalle(e){
  var v=num(e.volumen_ml),g=num(e.graduacion),n=num(e.bebidas),s=e.sexo,rg=REGIONES[e.region||'es'];
  if(!rg)return {error:'region'};
  if(!rg.sexo&&s!=='hombre'&&s!=='mujer')s='hombre';
  if(s!=='hombre'&&s!=='mujer')return {error:'sexo'};
  if(!(v>0&&v<=5000))return {error:'volumen_ml'};
  if(!(g>0&&g<=96))return {error:'graduacion'};
  if(!(n>0&&n<=100))return {error:'bebidas'};
  var etanol=v*g/100,gb=etanol*rg.d,gr=gb*n,lim=rg.lim[s],epi=rg.epi?rg.epi[s]:null;
  return {ube:gr/rg.g,ube_bebida:gb/rg.g,gramos:gr,gramos_bebida:gb,etanol_ml:etanol*n,limite_g:lim,limite_ube:lim/rg.g,
    pct_limite:gr/lim*100,supera_limite:gr>lim,episodio_g:epi,supera_episodio:!!epi&&gr>=epi};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ube;}
