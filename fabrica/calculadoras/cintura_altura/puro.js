/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/cintura_altura.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var c=num(e.cintura),a=num(e.altura),ed=num(e.edad);
  if(!(c>=40&&c<=250))return {error:'cintura'};
  if(!(a>=100&&a<=250))return {error:'altura'};
  if(!(ed>=18&&ed<=120&&ed===Math.floor(ed)))return {error:'edad'};
  var r=Math.round(c/a*1e9)/1e9,cat=r<0.4?0:r<0.5?1:r<0.6?2:3;
  return {ratio:r,categoria:cat,mitad_altura:a/2};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ratio;}
