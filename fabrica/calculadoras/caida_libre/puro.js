/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/caida_libre.py. */
function numCl(x,min,max){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&v>=min&&v<=max?v:NaN;
}
function detalle(e){
  var modo=e.modo;if(['altura','tiempo','lanz'].indexOf(modo)<0)return {error:'modo'};
  var g=numCl(e.g,1e-6,1000);if(isNaN(g))return {error:'g'};
  var h,tiempo,vel,ini,maxima,v0=0,subida=0,res;
  if(modo==='altura'){
    h=numCl(e.h,1e-9,1e7);if(isNaN(h))return {error:'h'};
    tiempo=Math.sqrt(2*h/g);vel=Math.sqrt(2*g*h);ini=maxima=h;res=tiempo;
  }else if(modo==='tiempo'){
    tiempo=numCl(e.t,1e-9,1e5);if(isNaN(tiempo))return {error:'t'};
    h=g*tiempo*tiempo/2;vel=g*tiempo;ini=maxima=h;res=h;
  }else{
    v0=numCl(e.v0,-1e5,1e5);if(isNaN(v0))return {error:'v0'};
    ini=numCl(e.h0,0,1e7);if(isNaN(ini))return {error:'h0'};
    if(ini===0&&v0<=0)return {error:'suelo'};
    vel=Math.sqrt(v0*v0+2*g*ini);
    tiempo=v0>=0?(v0+vel)/g:2*ini/(vel-v0);
    subida=v0>0?v0/g:0;
    maxima=ini+(v0>0?v0*v0/(2*g):0);
    res=maxima;
  }
  return {resultado:res,tiempo:tiempo,velocidad:vel,altura_max:maxima,t_subida:subida,altura_ini:ini,v0:v0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
