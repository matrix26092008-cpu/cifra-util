/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/desviacion_tipica.py
   (media = Σx/n; SC = Σ(x−media)²; poblacional SC/n; muestral SC/(n−1); desviación = raíz de la varianza). */
function sumaDt(v){var s=0,c=0,i,t,x;for(i=0;i<v.length;i++){x=v[i];t=s+x;if(Math.abs(s)>=Math.abs(x))c+=(s-t)+x;else c+=(x-t)+s;s=t;}return s+c;}
function detalle(e){
  var tipo=e.tipo===undefined?'muestral':e.tipo;
  if(tipo!=='poblacional'&&tipo!=='muestral')return {error:'tipo'};
  var D=e.datos;
  if(!Array.isArray(D)||D.length<2||D.length>500)return {error:'datos'};
  var i,x;
  for(i=0;i<D.length;i++){x=D[i];if(typeof x!=='number'||!isFinite(x)||Math.abs(x)>1e9)return {error:'datos'};}
  var n=D.length,media=sumaDt(D)/n,sc=sumaDt(D.map(function(v){return (v-media)*(v-media);}));
  var vp=sc/n,vm=sc/(n-1),dp=Math.sqrt(vp),dm=Math.sqrt(vm);
  return {resultado:tipo==='poblacional'?dp:dm,n:n,media:media,suma_cuadrados:sc,varianza_poblacional:vp,desviacion_poblacional:dp,
    varianza_muestral:vm,desviacion_muestral:dm,minimo:Math.min.apply(null,D),maximo:Math.max.apply(null,D)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
