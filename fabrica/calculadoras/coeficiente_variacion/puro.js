/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coeficiente_variacion.py
   (media = Σx/n; desviación = raíz de SC/n o SC/(n−1); CV = desviación/media·100). Datos >= 0 y media > 0. */
function sumaCv(v){var s=0,c=0,i,t,x;for(i=0;i<v.length;i++){x=v[i];t=s+x;if(Math.abs(s)>=Math.abs(x))c+=(s-t)+x;else c+=(x-t)+s;s=t;}return s+c;}
function resumenCv(D,tipo){
  if(!Array.isArray(D)||D.length<2||D.length>500)return null;
  var i,x;
  for(i=0;i<D.length;i++){x=D[i];if(typeof x!=='number'||!isFinite(x)||x<0||x>1e9)return null;}
  var n=D.length,media=sumaCv(D)/n;
  if(!(media>0))return null;
  var sc=sumaCv(D.map(function(v){return (v-media)*(v-media);}));
  var desv=Math.sqrt(sc/(tipo==='poblacional'?n:n-1));
  return {n:n,media:media,desv:desv,cv:100*desv/media};
}
function detalle(e){
  var tipo=e.tipo===undefined?'poblacional':e.tipo;
  if(tipo!=='poblacional'&&tipo!=='muestral')return {error:'tipo'};
  var a=resumenCv(e.datos_a,tipo);if(!a)return {error:'datos_a'};
  var b=resumenCv(e.datos_b,tipo);if(!b)return {error:'datos_b'};
  var mas=Math.abs(a.cv-b.cv)<=1e-9*Math.max(a.cv,b.cv,1)?0:(a.cv>b.cv?1:2);
  return {resultado:a.cv,n_a:a.n,media_a:a.media,desviacion_a:a.desv,cv_a:a.cv,n_b:b.n,media_b:b.media,desviacion_b:b.desv,cv_b:b.cv,mas_disperso:mas};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
