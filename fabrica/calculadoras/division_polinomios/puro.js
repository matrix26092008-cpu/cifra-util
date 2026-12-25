/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/division_polinomios.py. */
function coefsPol(texto){
  if(typeof texto!=='string')return null;
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),c=[],i;
  if(!tr.length||tr.length>7)return null;
  for(i=0;i<tr.length;i++){
    var t=tr[i].replace(',','.');
    if(!/^[+-]?(\d+(\.\d*)?|\.\d+)$/.test(t))return null;
    var v=Number(t);
    if(v!==0&&!(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))return null;
    c.push(v+0);
  }
  return recortarPol(c);
}
function recortarPol(c){while(c.length>1&&c[0]===0)c=c.slice(1);return c;}
function hornerPol(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s;}
function detalle(e){
  var a=coefsPol(e.p);if(!a)return {error:'p'};
  var b=coefsPol(e.d);if(!b)return {error:'d'};
  if(b[0]===0)return {error:'cero'};
  var x=e.x===undefined?0:e.x;
  if(x===''||x===null||typeof x==='boolean')return {error:'x'};
  x=Number(x);if(!(isFinite(x)&&Math.abs(x)<=1e4))return {error:'x'};
  var r=a.slice(),q=[],i,j;
  for(i=0;i<a.length-b.length+1;i++){
    var f=r[i]/b[0];q.push(f);
    for(j=0;j<b.length;j++){
      var resta=f*b[j],nuevo=r[i+j]-resta;
      if(Math.abs(nuevo)<=1e-12*(Math.abs(r[i+j])+Math.abs(resta)))nuevo=0;
      r[i+j]=nuevo;
    }
  }
  var resto;
  if(q.length){resto=r.slice(q.length);if(!resto.length)resto=[0];}else{q=[0];resto=r;}
  resto=recortarPol(resto);
  var sal={resultado:hornerPol(a,x),cociente:q,resto:resto,dividendo:a,divisor:b,valor_d:hornerPol(b,x),valor_q:hornerPol(q,x),valor_r:hornerPol(resto,x),raiz:b.length===2?-b[1]/b[0]:null};
  for(var k=0;k<7;k++){sal['q'+k]=k<q.length?q[q.length-1-k]:0;sal['r'+k]=k<resto.length?resto[resto.length-1-k]:0;}
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
