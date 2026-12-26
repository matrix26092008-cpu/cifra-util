/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ondas_estacionarias_cuerda_tubo.py. */
function numOE(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);if(!isFinite(v)||v<=0||v>1e9)return NaN;return v;
}
function detalle(e){
  var tipo=e.tipo===undefined?'s':e.tipo;
  if(tipo!=='s'&&tipo!=='a'&&tipo!=='c')return {error:'tipo'};
  var L=numOE(e.largo);if(isNaN(L))return {error:'largo'};
  var v=numOE(e.v);if(isNaN(v))return {error:'v'};
  var n=numOE(e.n===undefined?1:e.n);if(isNaN(n)||n!==Math.floor(n)||n>50)return {error:'n'};
  if(tipo==='c'&&n%2===0)return {error:'par'};
  var f1=v/((tipo==='c'?4:2)*L),f=n*f1,nodos,vientres;
  if(tipo==='s'){nodos=n+1;vientres=n;}
  else if(tipo==='a'){nodos=n;vientres=n+1;}
  else{nodos=vientres=(n+1)/2;}
  return {f:f,f1:f1,lam:v/f,nodos:nodos,vientres:vientres,resultado:f};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
