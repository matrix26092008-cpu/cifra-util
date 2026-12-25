/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/vertice_parabola.py. */
function numVp(x){
  if(x===undefined||x===null||x===''||typeof x==='boolean')return null;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=1e4)?v:null;
}
function detalle(e){
  var modo=e.modo===undefined?'abc':e.modo,i,v={},ids,a,b,c,h,k;
  if(modo==='abc')ids=['a','b','c'];else if(modo==='vertice')ids=['h','k','px','py'];else return {error:'modo'};
  for(i=0;i<ids.length;i++){v[ids[i]]=numVp(e[ids[i]]);if(v[ids[i]]===null)return {error:ids[i]};}
  if(modo==='abc'){
    a=v.a;b=v.b;c=v.c;if(Math.abs(a)<1e-6)return {error:'a'};
    h=-b/(2*a);k=c-b*b/(4*a);
  }else{
    h=v.h;k=v.k;
    if(Math.abs(v.px-h)<1e-3)return {error:'px'};
    if(Math.abs(v.py-k)<1e-3)return {error:'py'};
    a=(v.py-k)/((v.px-h)*(v.px-h));b=-2*a*h;c=a*h*h+k;
  }
  return {vertice_x:h+0,vertice_y:k+0,a:a,b:b+0,c:c+0,es_minimo:a>0?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:d.vertice_x;}
