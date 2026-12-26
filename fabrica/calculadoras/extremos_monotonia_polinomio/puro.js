/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/extremos_monotonia_polinomio.py. */
function coefsExt(texto){
  if(typeof texto!=='string')return null;
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),c=[],i;
  if(!tr.length||tr.length>4)return null;
  for(i=0;i<tr.length;i++){
    var t=tr[i].replace(',','.');
    if(!/^[+-]?(\d+(\.\d*)?|\.\d+)$/.test(t))return null;
    var v=Number(t);
    if(v!==0&&!(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))return null;
    c.push(v+0);
  }
  while(c.length>1&&c[0]===0)c=c.slice(1);
  return c;
}
function hornerExt(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s+0;}
function signoExt(v){return v>0?1:(v<0?-1:0);}
function detalle(e){
  var c=coefsExt(e.p);if(!c)return {error:'p'};
  var g=c.length-1,crit=[],tramos=[g===1?signoExt(c[0]):0],xmax=null,xmin=null,a=c[0],b=c[1],x;
  if(g===2){
    x=-b/(2*a)+0;crit=[x];tramos=[0-signoExt(a),signoExt(a)];
    if(a>0)xmin=x;else xmax=x;
  }else if(g===3){
    var k=c[2],disc=4*b*b-12*a*k;
    if(Math.abs(disc)<=1e-12*(4*b*b+Math.abs(12*a*k))){crit=[-b/(3*a)+0];tramos=[signoExt(a),signoExt(a)];}
    else if(disc<0)tramos=[signoExt(a)];
    else{
      var q=-(2*b+(b>=0?1:-1)*Math.sqrt(disc))/2;
      crit=[q/(3*a)+0,k/q+0].sort(function(u,v){return u-v;});
      tramos=[signoExt(a),0-signoExt(a),signoExt(a)];
      if(a>0){xmax=crit[0];xmin=crit[1];}else{xmax=crit[1];xmin=crit[0];}
    }
  }
  function y(v){return v===null?null:hornerExt(c,v);}
  var c1=crit.length?crit[0]:null,c2=crit.length>1?crit[1]:null;
  return {n_extremos:(xmax!==null?1:0)+(xmin!==null?1:0),grado:g,n_criticos:crit.length,
    x_max:xmax,y_max:y(xmax),x_min:xmin,y_min:y(xmin),x_c1:c1,y_c1:y(c1),x_c2:c2,y_c2:y(c2),tramos:tramos,coeficientes:c};
}
function calcular(e){var d=detalle(e);return d.error?null:d.n_extremos;}
