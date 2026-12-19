/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/categoria_peso_ipf.py */
function num(x){return (x===''||x===null||x===undefined)?NaN:Number(x);}
var LIMITES={hombre:[59,66,74,83,93,105,120],mujer:[47,52,57,63,69,76,84]},EXTRA_JOVEN={hombre:53,mujer:43};
function edadCat(e){return e<=18?'subjunior':e<=23?'junior':e<=39?'open':e<=49?'master1':e<=59?'master2':e<=69?'master3':'master4';}
function detalle(e){
  var w0=num(e.peso_corporal),an=num(e.anio_nacimiento),ac=num(e.anio_competicion);
  if(!LIMITES[e.sexo])return {error:'sexo'};
  if(!(w0>=30&&w0<=250))return {error:'peso_corporal'};
  if(!(an===Math.floor(an)&&ac===Math.floor(ac)))return {error:'anio'};
  var edad=ac-an;if(!(edad>=14&&edad<=100))return {error:'edad'};
  var cat=edadCat(edad),w=Math.round(w0*100),lims=LIMITES[e.sexo].slice();
  if(cat==='subjunior'||cat==='junior')lims.unshift(EXTRA_JOVEN[e.sexo]);
  var ant=null,r2=function(x){return Math.round(x*100)/100;};
  for(var i=0;i<lims.length;i++){
    if(w<=lims[i]*100)return {clase:lims[i],mas:false,limite_superior:lims[i],limite_inferior:ant,margen:r2(lims[i]-w/100),bajar_para_inferior:ant===null?null:r2(w/100-ant),edad:edad,categoria_edad:cat,tambien_open:edad>=19};
    ant=lims[i];
  }
  return {clase:lims[lims.length-1],mas:true,limite_superior:null,limite_inferior:ant,margen:null,bajar_para_inferior:r2(w/100-ant),edad:edad,categoria_edad:cat,tambien_open:edad>=19};
}
function calcular(e){var d=detalle(e);return d.error?null:d.clase;}
