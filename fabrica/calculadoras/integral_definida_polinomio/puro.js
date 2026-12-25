/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/integral_definida_polinomio.py. */
function coefsPol(texto){
  if(typeof texto!=='string')return null;
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),c=[],i;
  if(!tr.length||tr.length>6)return null;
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
function limiteInt(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  x=Number(x);return isFinite(x)&&Math.abs(x)<=1000?x:null;
}
function hornerPol(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s;}
function raicesPol(c,lo,hi){
  var g=c.length-1;if(g<1)return [];
  var pts=[lo].concat(raicesPol(c.slice(0,g).map(function(v,i){return v*(g-i);}),lo,hi),[hi]),sal=[],i,k;
  for(i=0;i+1<pts.length;i++){
    var u=pts[i],v=pts[i+1],fu=hornerPol(c,u),fv=hornerPol(c,v);
    if(fu===0){if(lo<u&&u<hi)sal.push(u);}
    else if((fu<0&&fv>0)||(fv<0&&fu>0)){
      var a=u,b=v;
      for(k=0;k<100;k++){
        var m=(a+b)/2,fm=hornerPol(c,m);
        if(fm===0){a=b=m;break;}
        if((fm<0)===(fu<0))a=m;else b=m;
      }
      sal.push((a+b)/2);
    }
  }
  return sal.sort(function(x,y){return x-y;}).filter(function(x,j,s){return !j||x!==s[j-1];});
}
function detalle(e){
  var c=coefsPol(e.p);if(!c)return {error:'p'};
  var a=limiteInt(e.a);if(a===null)return {error:'a'};
  var b=limiteInt(e.b);if(b===null)return {error:'b'};
  var g=c.length-1,prim=c.map(function(v,i){return v/(g-i+1);}).concat([0]);
  var lo=Math.min(a,b),hi=Math.max(a,b);
  var pts=[lo].concat(raicesPol(c,lo,hi).filter(function(r){return lo<r&&r<hi;}),[hi]);
  var pos=0,neg=0,cortes=[],signo=0,fin=lo,abs=c.map(Math.abs);
  for(var i=0;i+1<pts.length;i++){
    var u=pts[i],v=pts[i+1],dif=hornerPol(prim,v)-hornerPol(prim,u);
    if(dif>0)pos+=dif;else neg-=dif;
    if(v-u<=1e-7*(1+Math.abs(u)))continue;
    var m=(u+v)/2,pm=hornerPol(c,m);
    if(Math.abs(pm)<=1e-12*hornerPol(abs,Math.abs(m)))continue;
    var s=pm>0?1:-1;
    if(signo&&s!==signo)cortes.push((fin+u)/2);
    signo=s;fin=v;
  }
  var fa=hornerPol(prim,a),fb=hornerPol(prim,b),res=fb-fa+0;
  var sal={resultado:res,area:pos+neg,positiva:pos,negativa:neg,n_cortes:cortes.length,cortes:cortes,coefs:c,primitiva:prim,Fa:fa,Fb:fb,valor_medio:a!==b?res/(b-a):hornerPol(c,a)};
  for(var k=0;k<5;k++)sal['x'+(k+1)]=k<cortes.length?cortes[k]:0;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
