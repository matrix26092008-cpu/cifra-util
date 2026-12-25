/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/grasa_corporal_perimetros.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var s=e.sexo,h=num(e.altura),n=num(e.cuello),ab=num(e.abdomen),ed=num(e.edad),c,a,b,k;
  if(s!=='hombre'&&s!=='mujer')return {error:'sexo'};
  if(!(h>=120&&h<=230))return {error:'altura'};
  if(!(n>=20&&n<=70))return {error:'cuello'};
  if(!(ab>=40&&ab<=200))return {error:'abdomen'};
  if(!(ed>=18&&ed<=99&&ed===Math.floor(ed)))return {error:'edad'};
  if(s==='mujer'){
    var ca=num(e.cadera);
    if(!(ca>=50&&ca<=200))return {error:'cadera'};
    c=ab+ca-n;a=0.35004;b=0.22100;k=1.29579;
  }else{c=ab-n;a=0.19077;b=0.15456;k=1.0324;}
  if(!(c>0))return {error:'rango'};
  var d=-a*(Math.log(c)/Math.LN10)+b*(Math.log(h)/Math.LN10)+k,g=100*(4.95/d-4.50);
  if(!(g>=2&&g<=60))return {error:'rango'};
  return {grasa:g,densidad:d,resto:100-g};
}
function calcular(e){var d=detalle(e);return d.error?null:d.grasa;}
