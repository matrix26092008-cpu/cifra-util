/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/percentil_peso_talla_bebe.py. Usa la variable global DATOS:
   {peso:{nino:[[L,M,S] por mes 0..60], nina:[...]}, talla:{nino:[...], nina:[...]}} (OMS, Patrones de Crecimiento Infantil). */
function num(x){return (x===''||x===null||x===undefined||typeof x==='boolean')?NaN:Number(x);}
var LB_KG=0.45359237,IN_CM=2.54;
function corte(L,M,S,k){return L!==0?M*Math.pow(1+L*S*k,1/L):M*Math.exp(S*k);}
function zLms(y,L,M,S,restringido){
  var z=L===0?Math.log(y/M)/S:(Math.pow(y/M,L)-1)/(L*S);
  if(restringido){
    if(z>3){var a=corte(L,M,S,3),b=corte(L,M,S,2);return 3+(y-a)/(a-b);}
    if(z<-3){var c=corte(L,M,S,-3),d=corte(L,M,S,-2);return -3+(y-c)/(d-c);}
  }
  return z;
}
function erf(x){
  /* Función de error: serie de Maclaurin si |x|<3, fracción de erfc (aproximación de Numerical Recipes, error relativo menor de 1,2e-7) si no */
  var ax=Math.abs(x),r;
  if(ax<3){var t=ax,s=ax,n=0;while(Math.abs(t)>1e-17*Math.abs(s)){n++;t*=-ax*ax/n;s+=t/(2*n+1);if(n>200)break;}r=2/Math.sqrt(Math.PI)*s;}
  else{var tt=1/(1+0.5*ax),p=tt*Math.exp(-ax*ax-1.26551223+tt*(1.00002368+tt*(0.37409196+tt*(0.09678418+tt*(-0.18628806+tt*(0.27886807+tt*(-1.13520398+tt*(1.48851587+tt*(-0.82215223+tt*0.17087277)))))))));r=1-p;}
  return x<0?-r:r;
}
function percentilDe(z){return 100*0.5*(1+erf(z/Math.SQRT2));}
function detalle(e){
  if(!(e.sexo==='nino'||e.sexo==='nina'))return {error:'sexo'};
  var m=num(e.meses),p=num(e.peso),t=num(e.talla);
  if(!(m>=0&&m<=60&&m===Math.floor(m)))return {error:'meses'};
  if(e.unidades==='imperial'){p=p*LB_KG;t=t*IN_CM;}
  if(!(p>=1&&p<=30))return {error:'peso'};
  if(!(t>=35&&t<=125))return {error:'talla'};
  var P=DATOS.peso[e.sexo][m],T=DATOS.talla[e.sexo][m];
  var zp=zLms(p,P[0],P[1],P[2],true),zt=zLms(t,T[0],T[1],T[2],false);
  return {percentil_peso:percentilDe(zp),z_peso:zp,mediana_peso:P[1],percentil_talla:percentilDe(zt),z_talla:zt,mediana_talla:T[1],peso_kg:p,talla_cm:t};
}
function calcular(e){var d=detalle(e);return d.error?null:d.percentil_peso;}
