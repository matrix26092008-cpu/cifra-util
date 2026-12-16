/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/agua_diaria.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
function detalle(e){
  var ed=num(e.edad),sx=e.sexo,si=(e.situacion===undefined||e.situacion===''||e.situacion===null)?'ninguna':e.situacion;
  if(!(sx==='hombre'||sx==='mujer'))return {error:'sexo'};
  if(!(ed>=1&&ed<=110&&ed===Math.floor(ed)))return {error:'edad'};
  if(!(si==='ninguna'||si==='lactancia'))return {error:'situacion'};
  if(si!=='ninguna'&&!(sx==='mujer'&&ed>=14))return {error:'situacion'};
  var lo,hi;
  if(ed===1){lo=1100;hi=1200;}
  else if(ed<=3){lo=hi=1300;}
  else if(ed<=8){lo=hi=1600;}
  else if(ed<=13){lo=hi=(sx==='hombre'?2100:1900);}
  else{lo=hi=(sx==='hombre'?2500:2000);}
  var x=si==='lactancia'?700:0;
  return {ml_min:lo+x,ml_max:hi+x};
}
function calcular(e){var d=detalle(e);return d.error?null:d.ml_min;}
