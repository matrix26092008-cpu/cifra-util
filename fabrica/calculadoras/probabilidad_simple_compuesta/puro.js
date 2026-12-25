/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/probabilidad_simple_compuesta.py
   (Laplace: P = favorables/posibles; independientes: P(A∩B) = P(A)·P(B); P(A∪B) = P(A)+P(B)−P(A∩B)). Salidas en %. */
var MAX_CASOS=1000000;
function enteroP(x,min,max){return typeof x==='number'&&isFinite(x)&&Math.floor(x)===x&&x>=min&&x<=max;}
function detalle(e){
  var que=e.que===undefined?'union':e.que;
  if(que!=='union'&&que!=='interseccion')return {error:'que'};
  var na=e.posibles_a,fa=e.favorables_a,nb=e.posibles_b,fb=e.favorables_b;
  if(!enteroP(na,1,MAX_CASOS))return {error:'posibles_a'};
  if(!enteroP(fa,0,na))return {error:'favorables_a'};
  if(!enteroP(nb,1,MAX_CASOS))return {error:'posibles_b'};
  if(!enteroP(fb,0,nb))return {error:'favorables_b'};
  var total=na*nb,ambos=fa*fb,soloA=fa*(nb-fb),soloB=(na-fa)*fb,ninguno=(na-fa)*(nb-fb);
  function pc(k){return 100*k/total;}
  var union=pc(ambos+soloA+soloB),inter=pc(ambos);
  return {resultado:que==='union'?union:inter,p_a:100*fa/na,p_b:100*fb/nb,p_no_a:100*(na-fa)/na,p_no_b:100*(nb-fb)/nb,
    p_interseccion:inter,p_union:union,p_solo_a:pc(soloA),p_solo_b:pc(soloB),p_ninguno:pc(ninguno),p_exactamente_uno:pc(soloA+soloB)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
