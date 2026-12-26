/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/raices_polinomio.py. Todo con enteros exactos. */
function coefsRP(texto){
  if(typeof texto!=='string')return 'p';
  var tr=texto.replace(/\u2212/g,'-').split(/[ \t\r\n;]+|,(?=[ \t\r\n;]|$)/).filter(function(t){return t!=='';}),i;
  if(tr.length!==4&&tr.length!==5)return 'p';
  var c=[];
  for(i=0;i<tr.length;i++){
    if(!/^[+-]?\d{1,4}$/.test(tr[i]))return 'p';
    var v=Number(tr[i])+0;
    if(Math.abs(v)>1000)return 'p';
    c.push(v);
  }
  return c[0]===0?'cero':c;
}
function mcdRP(a,b){a=Math.abs(a);b=Math.abs(b);while(b){var t=a%b;a=b;b=t;}return a;}
function divisoresRP(n){n=Math.abs(n);var s=[];for(var d=1;d<=n;d++)if(n%d===0)s.push(d);return s;}
function candidatasRP(c){
  var s=[];
  divisoresRP(c[0]).forEach(function(q){divisoresRP(c[c.length-1]).forEach(function(r){if(mcdRP(r,q)===1){s.push([-r,q]);s.push([r,q]);}});});
  return s.sort(function(a,b){return a[0]/a[1]-b[0]/b[1];});
}
function dividirRP(c,r,q){
  var coc=[],arrastre=0;
  for(var i=0;i<c.length-1;i++){
    var t=c[i]+arrastre;
    if(t%q!==0)return null;
    coc.push(t/q+0);
    arrastre=r*(t/q);
  }
  return c[c.length-1]+arrastre===0?coc:null;
}
function dosCuadraticosRP(c){
  var A=c[0],B=c[1],C=c[2],D=c[3],E=c[4],ds=divisoresRP(A),ms=divisoresRP(E);
  for(var x=0;x<ds.length;x++){
    var d=ds[x],g=A/d;
    for(var y=0;y<ms.length;y++){
      var fs=[-ms[y],ms[y]];
      for(var z=0;z<2;z++){
        var f=fs[z],i=E/f,det=g*f-d*i,pares=[];
        if(det){
          var ne=B*f-d*D,nh=g*D-i*B;
          if(ne%det===0&&nh%det===0)pares.push([ne/det+0,nh/det+0]);
        }else{
          var disc=B*B-4*g*d*(C-d*i-f*g);
          if(disc>=0){
            var raiz=Math.round(Math.sqrt(disc));
            if(raiz*raiz===disc){
              [-raiz,raiz].forEach(function(s){
                if((B+s)%(2*g)===0){var e=(B+s)/(2*g)+0;if((B-g*e)%d===0)pares.push([e,(B-g*e)/d+0]);}
              });
            }
          }
        }
        for(var k=0;k<pares.length;k++){
          var e=pares[k][0],h=pares[k][1];
          if(d*h+e*g===B&&d*i+e*h+f*g===C&&e*i+f*h===D)return [[d,e,f],[g,h,i]];
        }
      }
    }
  }
  return null;
}
function compararListasRP(a,b){for(var i=0;i<a.length;i++)if(a[i]!==b[i])return a[i]-b[i];return 0;}
function detalle(e){
  var c=coefsRP(e.p);
  if(typeof c==='string')return {error:c};
  var original=c.slice(),k=0;
  c.forEach(function(v){k=mcdRP(k,v);});
  if(c[0]<0)k=-k;
  c=c.map(function(v){return v/k+0;});
  var raices=[],lineales=[];
  while(c.length>1&&c[c.length-1]===0){c=c.slice(0,-1);raices.push([0,1]);lineales.push([1,0]);}
  var candidatas=c.length>1?candidatasRP(c):[];
  candidatas.forEach(function(f){
    while(c.length>1){
      var coc=dividirRP(c,f[0],f[1]);
      if(coc===null)break;
      c=coc;raices.push([f[0],f[1]]);lineales.push([f[1],-f[0]+0]);
    }
  });
  var otros=[];
  if(c.length>1){var partes=c.length===5?dosCuadraticosRP(c):null;otros=partes?partes.sort(compararListasRP):[c];}
  lineales.sort(function(a,b){return b[1]/b[0]-a[1]/a[0];});
  var factores=[];
  lineales.concat(otros).forEach(function(f){
    var u=factores[factores.length-1];
    if(u&&u[0].join()===f.join())u[1]++;else factores.push([f,1]);
  });
  var reales=[];
  otros.forEach(function(f){
    if(f.length===3){var disc=f[1]*f[1]-4*f[0]*f[2];if(disc>0)reales.push((-f[1]-Math.sqrt(disc))/(2*f[0]),(-f[1]+Math.sqrt(disc))/(2*f[0]));}
  });
  raices.sort(function(a,b){return a[0]/a[1]-b[0]/b[1];});
  var distintas=[],grado=0;
  raices.forEach(function(f){if(!distintas.some(function(g){return g[0]===f[0]&&g[1]===f[1];}))distintas.push(f);});
  otros.forEach(function(f){grado+=f.length-1;});
  var sal={resultado:raices.length,n_racionales:raices.length,n_distintas:distintas.length,contenido:k,grado_resto:grado,
    n_factores:lineales.length+otros.length,coeficientes:original,raices:distintas,factores:factores,candidatas:candidatas,
    irracionales:reales.sort(function(a,b){return a-b;})};
  for(var n=0;n<4;n++)sal['raiz'+(n+1)]=n<raices.length?raices[n][0]/raices[n][1]+0:null;
  return sal;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
