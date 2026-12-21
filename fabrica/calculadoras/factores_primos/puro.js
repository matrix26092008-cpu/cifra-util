/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/factores_primos.py */
function entFp(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&v>=1&&v<=1000000000000?v:NaN;
}
function esPrimoFp(n){
  if(n<2)return false;if(n<4)return true;if(n%2===0)return false;
  for(var p=3;p*p<=n;p+=2){if(n%p===0)return false;}
  return true;
}
function detalle(e){
  var n=entFp(e.numero);if(isNaN(n))return {error:'numero'};
  var f=[],m=n,p=2,c;
  while(p*p<=m){c=0;while(m%p===0){m/=p;c++;}if(c)f.push({p:p,e:c});p+=(p===2?1:2);}
  if(m>1)f.push({p:m,e:1});
  var div=[1],suma=1,cant=1,tot=0;
  f.forEach(function(x){
    var nuevo=[];div.forEach(function(d){var q=1;for(var k=0;k<=x.e;k++){nuevo.push(d*q);q*=x.p;}});div=nuevo;
    var t=1,sx=1;for(var k=1;k<=x.e;k++){t*=x.p;sx+=t;}suma*=sx;cant*=x.e+1;tot+=x.e;
  });
  div.sort(function(a,b){return a-b;});
  var ant=n-1;while(ant>=2&&!esPrimoFp(ant))ant--;
  var sig=n+1;while(!esPrimoFp(sig))sig++;
  return {factores:f,es_primo:esPrimoFp(n),cantidad_divisores:cant,suma_divisores:suma,total_factores:tot,distintos:f.length,
    divisores:div,primo_anterior:ant>=2?ant:0,primo_siguiente:sig};
}
function calcular(e){var d=detalle(e);return d.error?null:d.cantidad_divisores;}
