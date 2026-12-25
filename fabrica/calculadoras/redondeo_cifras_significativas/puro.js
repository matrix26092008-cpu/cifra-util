/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/redondeo_cifras_significativas.py: aritmética decimal
   exacta con enteros grandes (valor = c · 10^e), sin redondeos binarios. */
function ceros(k){return new Array(k+1).join('0');}
function diezA(k){return BigInt('1'+ceros(k));}
function numRed(x){
  if(x===null||x===undefined||typeof x==='boolean')return null;
  var s=String(x).trim().replace(/−/g,'-').replace(/,/g,'.');
  var m=/^([+-]?)(\d+(?:\.\d*)?|\.\d+)(?:[eE]([+-]?\d{1,2}))?$/.exec(s);if(!m)return null;
  var p=m[2].split('.'),dig=p[0]+(p[1]||'');if(dig.length>30)return null;
  var e=(m[3]?parseInt(m[3],10):0)-(p[1]?p[1].length:0),sig=dig.replace(/^0+/,'');
  var adj=sig?sig.length-1+e:null;
  if(adj!==null&&(adj<-12||adj>12))return null;
  return {neg:m[1]==='-'&&!!sig,c:BigInt(dig),e:e,adj:adj,cifras:dig,dec:p[1]?p[1].length:0,expo:!!m[3]};
}
function entRed(x,lo,hi){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return v>=lo&&v<=hi&&v===Math.floor(v)?v:null;
}
/* coeficiente entero (en valor absoluto) de d redondeado en la posición 10^q */
function enPosicion(d,q){
  if(d.e>=q)return d.c*diezA(d.e-q);
  var div=diezA(q-d.e),r=d.c/div;
  return (d.c%div)*BigInt(2)>=div?r+BigInt(1):r;
}
function textoFijo(coef,q,neg){
  var s=coef.toString();
  if(q>=0)s=coef===BigInt(0)?'0':s+ceros(q);
  else{if(s.length<=-q)s=ceros(-q-s.length+1)+s;s=s.slice(0,s.length+q)+'.'+s.slice(s.length+q);}
  return (neg&&coef!==BigInt(0)?'-':'')+s;
}
function detalle(e){
  var modo=e.modo===undefined?'decimales':e.modo;
  if(modo!=='decimales'&&modo!=='significativas')return {error:'modo'};
  var d=numRed(e.numero);if(d===null)return {error:'numero'};
  var n=modo==='decimales'?entRed(e.cifras,0,12):entRed(e.cifras,1,15);
  if(n===null)return {error:modo==='decimales'?'cifras':'cifras_sig'};
  var q,coef;
  if(modo==='decimales'){q=-n;coef=enPosicion(d,q);}
  else if(d.adj===null){q=0;coef=BigInt(0);}
  else{
    q=d.adj-n+1;coef=enPosicion(d,q);
    if(coef.toString().length-1+q>d.adj){q=q+1;coef=enPosicion(d,q);}
  }
  var cero=coef===BigInt(0),neg=d.neg&&!cero;
  var texto=textoFijo(coef,q,neg);
  var m=Math.min(q,d.e),dif=coef*diezA(q-m)-d.c*diezA(d.e-m),sentido=0;
  if(dif!==BigInt(0))sentido=(dif>BigInt(0))!==d.neg?1:-1;
  if(dif<BigInt(0))dif=-dif;
  var ea=Number(dif.toString()+'e'+m);
  var mantisa='0',exponente=0;
  if(!cero){
    var c=coef.toString();exponente=c.length-1+q;
    if(modo==='significativas')c=c.slice(0,n);
    mantisa=(neg?'-':'')+c.charAt(0)+(c.length>1?'.'+c.slice(1):'');
  }
  var rel=d.adj===null?null:ea/Number(d.c.toString()+'e'+d.e);
  return {redondeado:Number(texto),texto:texto,error_absoluto:ea,error_relativo:rel,error_porcentual:rel===null?null:100*rel,
    cota:Number('5e'+(q-1)),posicion:q,sentido:sentido,mantisa:mantisa,exponente:exponente};
}
function calcular(e){var d=detalle(e);return d.error?null:d.redondeado;}
