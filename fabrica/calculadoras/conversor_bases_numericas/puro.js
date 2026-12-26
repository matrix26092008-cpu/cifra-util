/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/conversor_bases_numericas.py */
var CIFRAS_BN='0123456789ABCDEF',LIMITE_BN=4294967295;
function baseBn(x){var s=String(x);return (typeof x!=='boolean'&&(s==='2'||s==='8'||s==='10'||s==='16'))?+s:0;}
function aBaseBn(n,b){var r='';do{r=CIFRAS_BN.charAt(n%b)+r;n=Math.floor(n/b);}while(n>0);return r;}
function detalle(e){
  var o=baseBn(e.origen);if(!o)return {error:'origen'};
  var d=baseBn(e.destino);if(!d)return {error:'destino'};
  if(typeof e.numero!=='string')return {error:'numero'};
  var t=e.numero.replace(/ /g,'').toUpperCase(),i,n=0,v,p;
  if(!t||t.length>40)return {error:'numero'};
  for(i=0;i<t.length;i++){v=CIFRAS_BN.indexOf(t.charAt(i));if(v<0||v>=o)return {error:'numero'};}
  t=t.replace(/^0+/,'')||'0';
  for(i=0;i<t.length;i++)n=n*o+CIFRAS_BN.indexOf(t.charAt(i));
  if(n>LIMITE_BN)return {error:'numero'};
  var terminos=[],divisiones=[],q=n;
  for(i=0;i<t.length;i++){p=t.length-1-i;v=CIFRAS_BN.indexOf(t.charAt(i));terminos.push({cifra:t.charAt(i),valor:v,exponente:p,producto:v*Math.pow(o,p)});}
  while(d!==10){divisiones.push({dividendo:q,cociente:Math.floor(q/d),resto:q%d,cifra:CIFRAS_BN.charAt(q%d)});q=Math.floor(q/d);if(q===0)break;}
  return {decimal:n,binario:aBaseBn(n,2),octal:aBaseBn(n,8),hexadecimal:aBaseBn(n,16),resultado:aBaseBn(n,d),entrada_normalizada:t,origen:o,destino:d,terminos:terminos,divisiones:divisiones};
}
function calcular(e){var d=detalle(e);return d.error?null:d.decimal;}
