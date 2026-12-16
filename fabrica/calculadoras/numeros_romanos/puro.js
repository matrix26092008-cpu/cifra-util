/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/numeros_romanos.py */
var VALORES_NR=[[1000,'M'],[900,'CM'],[500,'D'],[400,'CD'],[100,'C'],[90,'XC'],[50,'L'],[40,'XL'],[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']];
var VALOR_NR={I:1,V:5,X:10,L:50,C:100,D:500,M:1000};
var ROMANO_NR=/^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$/;
function aRomanoNr(n){var r='',i;for(i=0;i<VALORES_NR.length;i++){while(n>=VALORES_NR[i][0]){r+=VALORES_NR[i][1];n-=VALORES_NR[i][0];}}return r;}
function desdeRomanoNr(t){
  var tot=0,i,v;
  for(i=0;i<t.length;i++){v=VALOR_NR[t.charAt(i)];tot+=(i+1<t.length&&VALOR_NR[t.charAt(i+1)]>v)?-v:v;}
  return tot;
}
/* Desglose por grupos de símbolos, p. ej. 1994 -> M + CM + XC + IV */
function partesNr(n){
  var out=[],i;
  for(i=0;i<VALORES_NR.length;i++){while(n>=VALORES_NR[i][0]){out.push({simbolo:VALORES_NR[i][1],valor:VALORES_NR[i][0]});n-=VALORES_NR[i][0];}}
  return out;
}
function detalle(e){
  var v=e.valor;
  if(v===null||v===undefined||typeof v==='boolean')return {error:'valor'};
  if(typeof v==='number'){if(!isFinite(v)||v!==Math.floor(v))return {error:'valor'};v=String(v);}
  var t=String(v).replace(/^\s+|\s+$/g,'').toUpperCase(),n;
  if(/^[0-9]+$/.test(t)){
    n=parseInt(t,10);
    if(n<1||n>3999)return {error:'valor'};
    return {numero:n,romano:aRomanoNr(n),sentido:'a_romano',partes:partesNr(n)};
  }
  if(t!==''&&ROMANO_NR.test(t)){n=desdeRomanoNr(t);return {numero:n,romano:t,sentido:'a_numero',partes:partesNr(n)};}
  return {error:'valor'};
}
function calcular(e){var d=detalle(e);return d.error?null:d.numero;}
