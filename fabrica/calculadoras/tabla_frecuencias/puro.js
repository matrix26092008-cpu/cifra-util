/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/tabla_frecuencias.py. */
function detalle(e){
  var D=e.datos,i,x;
  if(!Array.isArray(D)||D.length<1||D.length>500)return {error:'datos'};
  var texto=typeof D[0]==='string';
  for(i=0;i<D.length;i++){
    x=D[i];
    if(texto){if(typeof x!=='string'||x.length<1||Array.from(x).length>30)return {error:'datos'};}
    else if(typeof x!=='number'||!isFinite(x)||Math.abs(x)>1e12)return {error:'datos'};
  }
  var frec=new Map(),orden=[];
  for(i=0;i<D.length;i++){x=D[i];if(!frec.has(x)){frec.set(x,0);orden.push(x);}frec.set(x,frec.get(x)+1);}
  if(orden.length>40)return {error:'distintos'};
  if(!texto)orden.sort(function(a,b){return a-b;});
  var n=D.length,abs=orden.map(function(v){return frec.get(v);}),acu=[],t=0,max=0;
  abs.forEach(function(f){t+=f;acu.push(t);if(f>max)max=f;});
  return {resultado:max,n:n,distintos:orden.length,frecuencia_max:max,relativa_max:max/n,porcentaje_max:100*max/n,categorico:texto,
    valores:orden,absolutas:abs,relativas:abs.map(function(f){return f/n;}),acumuladas:acu,relativas_acumuladas:acu.map(function(f){return f/n;})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
