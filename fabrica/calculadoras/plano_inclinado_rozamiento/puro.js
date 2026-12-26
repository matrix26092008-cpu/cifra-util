/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/plano_inclinado_rozamiento.py. */
function numPi(x,min,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=min&&v<=max?v:NaN;
}
function detalle(e){
  var m=numPi(e.m,1e-9,1e9);if(isNaN(m))return {error:'m'};
  var ang=numPi(e.ang,0,89);if(isNaN(ang))return {error:'ang'};
  var mus=numPi(e.mus,0,10);if(isNaN(mus))return {error:'mus'};
  var muk=numPi(e.muk,0,10);if(isNaN(muk))return {error:'muk'};
  if(muk>mus)return {error:'muk_mayor'};
  var g=numPi(e.g,1e-6,1000);if(isNaN(g))return {error:'g'};
  var l=numPi(e.l,1e-9,1e7);if(isNaN(l))return {error:'l'};
  var r=ang*Math.PI/180,px=m*g*Math.sin(r),normal=m*g*Math.cos(r),maximo=mus*normal;
  var quieto=px<=maximo*(1+1e-12),roz=quieto?px:muk*normal,a=quieto?0:(px-roz)/m;
  return {resultado:a,peso:m*g,px:px,normal:normal,roz_max:maximo,rozamiento:roz,quieto:quieto,
    tiempo:quieto?null:Math.sqrt(2*l/a),velocidad:quieto?null:Math.sqrt(2*a*l),angulo_limite:Math.atan(mus)*180/Math.PI};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
