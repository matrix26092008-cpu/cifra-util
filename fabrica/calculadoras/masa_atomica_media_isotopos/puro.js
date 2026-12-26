/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/masa_atomica_media_isotopos.py. */
function numMa(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)?n:NaN;
}
function vacioMa(x){return x===''||x===null||x===undefined;}
function detalle(e){
  var suma=0,producto=0,filas=0,i,m,a;
  for(i=1;i<=4;i++){
    if(vacioMa(e['m'+i])&&vacioMa(e['a'+i]))continue;
    m=numMa(e['m'+i]);if(isNaN(m)||m<=0||m>400)return {error:'m'+i};
    a=numMa(e['a'+i]);if(isNaN(a)||a<0||a>100)return {error:'a'+i};
    suma+=a;producto+=m*a;filas++;
  }
  if(filas===0)return {error:'m1'};
  if(Math.abs(suma-100)>0.1+1e-9)return {error:'suma'};
  var media=producto/suma;
  return {resultado:media,masa_media:media,suma_abundancias:suma,n_isotopos:filas};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
