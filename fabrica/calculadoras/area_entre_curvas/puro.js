/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/area_entre_curvas.py. */
function recortaAE(c){while(c.length>1&&c[0]===0)c=c.slice(1);return c;}
function coefsAE(texto){
  if(typeof texto!=='string')return null;
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),c=[],i;
  if(!tr.length||tr.length>6)return null;
  for(i=0;i<tr.length;i++){
    var t=tr[i].replace(',','.');
    if(!/^[+-]?([0-9]+(\.[0-9]*)?|\.[0-9]+)$/.test(t))return null;
    var v=Number(t);
    if(v!==0&&!(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))return null;
    c.push(v+0);
  }
  return recortaAE(c);
}
/* vacío -> undefined (automático); no válido -> null */
function limiteAE(x){
  if(x===''||x===null||x===undefined)return undefined;
  if(typeof x==='boolean')return null;
  x=Number(x);return isFinite(x)&&Math.abs(x)<=1000?x+0:null;
}
function hornerAE(c,x){var s=0;for(var i=0;i<c.length;i++)s=s*x+c[i];return s;}
function raicesAE(c,lo,hi){
  var g=c.length-1;if(g<1)return [];
  var criticos=raicesAE(c.slice(0,g).map(function(v,i){return v*(g-i);}),lo,hi),pts=[lo].concat(criticos,[hi]),escala=c.map(Math.abs),i,k;
  var sal=criticos.filter(function(r){return Math.abs(hornerAE(c,r))<=1e-9*hornerAE(escala,Math.abs(r));});
  for(i=0;i+1<pts.length;i++){
    var u=pts[i],v=pts[i+1],fu=hornerAE(c,u),fv=hornerAE(c,v);
    if((fu<0&&fv>0)||(fv<0&&fu>0)){
      var a=u,b=v;
      for(k=0;k<200;k++){
        var m=(a+b)/2,fm=hornerAE(c,m);
        if(fm===0){a=b=m;break;}
        if((fm<0)===(fu<0))a=m;else b=m;
      }
      sal.push((a+b)/2);
    }
  }
  sal.sort(function(x,y){return x-y;});
  var unicas=[];
  sal.forEach(function(r){
    if(unicas.length){
      var ult=unicas[unicas.length-1],medio=(ult+r)/2;
      if(r-ult<=1e-6*(1+Math.abs(r))||Math.abs(hornerAE(c,medio))<=1e-12*hornerAE(escala,Math.abs(medio))){
        if(criticos.indexOf(r)>=0)unicas[unicas.length-1]=r;
        return;
      }
    }
    unicas.push(r);
  });
  return unicas;
}
function detalle(e){
  var cp=coefsAE(e.p);if(!cp)return {error:'p'};
  var cq=coefsAE(e.q);if(!cq)return {error:'q'};
  var a=limiteAE(e.a);if(a===null)return {error:'a'};
  var b=limiteAE(e.b);if(b===null)return {error:'b'};
  var n=Math.max(cp.length,cq.length),dif=[],i;
  for(i=0;i<n;i++){
    var x=i<n-cp.length?0:cp[i-(n-cp.length)],y=i<n-cq.length?0:cq[i-(n-cq.length)];
    dif.push(x-y);
  }
  dif=recortaAE(dif);
  if(dif.length===1&&dif[0]===0)return {error:'iguales'};
  var g=dif.length-1,cota=1+Math.max.apply(null,dif.map(function(v){return Math.abs(v/dif[0]);}));
  var cortes=raicesAE(dif,-cota,cota).map(function(r){return r+0;});
  if(a===undefined&&b===undefined&&cortes.length<2)return {error:'cortes'};
  if(a===undefined){if(!cortes.length)return {error:'cortes'};a=cortes[0];}
  if(b===undefined){if(!cortes.length)return {error:'cortes'};b=cortes[cortes.length-1];}
  var prim=dif.map(function(v,j){return v/(g-j+1);}).concat([0]),lo=Math.min(a,b),hi=Math.max(a,b);
  var pts=[lo].concat(cortes.filter(function(r){return lo<r&&r<hi;}),[hi]),area=0;
  for(i=0;i+1<pts.length;i++)area+=Math.abs(hornerAE(prim,pts[i+1])-hornerAE(prim,pts[i]));
  var sal={resultado:area,area:area,integral:hornerAE(prim,b)-hornerAE(prim,a)+0,a:a,b:b,n_cortes:cortes.length,cortes:cortes,tramos:pts.length-1,coefs_p:cp,coefs_q:cq,diferencia:dif};
  for(var k=0;k<5;k++)sal['x'+(k+1)]=k<cortes.length?cortes[k]:0;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
