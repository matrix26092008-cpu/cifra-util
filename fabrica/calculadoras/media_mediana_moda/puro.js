/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/media_mediana_moda.py
   (INE, Manual básico de Estadística, cap. 8: media = Σx/n; mediana = valor central o media de los dos centrales; moda = valor más frecuente). */
function detalle(e){
  var D=e.datos;
  if(!Array.isArray(D)||D.length<1||D.length>500)return {error:'datos'};
  var i,x,orden=[],suma=0;
  for(i=0;i<D.length;i++){x=D[i];if(typeof x!=='number'||!isFinite(x)||Math.abs(x)>1e12)return {error:'datos'};orden.push(x);}
  orden.sort(function(a,b){return a-b;});
  var n=orden.length,frec={},fmax=0,h=n>>1;
  /* suma compensada (Neumaier) para acercarse a math.fsum */
  var c=0,t;for(i=0;i<n;i++){x=orden[i];t=suma+x;if(Math.abs(suma)>=Math.abs(x))c+=(suma-t)+x;else c+=(x-t)+suma;suma=t;}
  suma+=c;
  var mediana=n%2?orden[h]:(orden[h-1]+orden[h])/2;
  for(i=0;i<n;i++){frec[orden[i]]=(frec[orden[i]]||0)+1;if(frec[orden[i]]>fmax)fmax=frec[orden[i]];}
  var modas=[];for(i=0;i<n;i++){if(frec[orden[i]]===fmax&&(i===0||orden[i]!==orden[i-1]))modas.push(orden[i]);}
  return {n:n,suma:suma,media:suma/n,mediana:mediana,modas:modas,num_modas:modas.length,moda_menor:modas[0],frecuencia_moda:fmax,sin_repetidos:(fmax===1&&n>1),
    minimo:orden[0],maximo:orden[n-1],rango:orden[n-1]-orden[0]};
}
function calcular(e){var d=detalle(e);return d.error?null:d.media;}
