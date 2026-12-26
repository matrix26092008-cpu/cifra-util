/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tercera_ley_kepler.py. */
var G_KP=6.67430e-11,C_KMS=299792.458;
function numKp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>0&&v<=1e18?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['t','a','m','c'].indexOf(modo)<0)return {error:'modo'};
  var m,a,t,a2,periodo2,razon,P2=4*Math.PI*Math.PI;
  if(modo==='t'){
    m=numKp(e.m);if(isNaN(m))return {error:'m'};
    a=numKp(e.a);if(isNaN(a))return {error:'a'};
    t=2*Math.PI*Math.sqrt(Math.pow(a*1000,3)/(G_KP*m*1e24))/86400;
  }else if(modo==='a'){
    m=numKp(e.m);if(isNaN(m))return {error:'m'};
    t=numKp(e.t);if(isNaN(t))return {error:'t'};
    a=Math.cbrt(G_KP*m*1e24*Math.pow(t*86400,2)/P2)/1000;
  }else{
    a=numKp(e.a);if(isNaN(a))return {error:'a'};
    t=numKp(e.t);if(isNaN(t))return {error:'t'};
    m=P2*Math.pow(a*1000,3)/(G_KP*Math.pow(t*86400,2))/1e24;
    if(modo==='c'){
      a2=numKp(e.a2);if(isNaN(a2))return {error:'a2'};
      razon=(a2/a)*Math.sqrt(a2/a);periodo2=t*razon;
    }
  }
  var velocidad=2*Math.PI*a/(t*86400),k=Math.pow(t*86400,2)/Math.pow(a*1000,3);
  var res={t:t,a:a,m:m,c:periodo2}[modo];
  if(![res,t,a,m,k].every(function(x){return isFinite(x)&&x>0;})||velocidad>=C_KMS)return {error:'rango'};
  var d={resultado:res,periodo:t,semieje:a,masa:m,constante:k,velocidad:velocidad};
  if(modo==='c'){d.periodo2=periodo2;d.razon=razon;}
  return d;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
