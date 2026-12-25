/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/sistema_ecuaciones_3x3.py. Fracciones exactas con BigInt. */
var CAMPOS3=['a1','b1','c1','d1','a2','b2','c2','d2','a3','b3','c3','d3'];
var B0=BigInt(0),B1=BigInt(1),B10=BigInt(10);
function mcdB(a,b){if(a<B0)a=-a;if(b<B0)b=-b;while(b){var t=a%b;a=b;b=t;}return a;}
function fr(n,d){if(d<B0){n=-n;d=-d;}var g=mcdB(n,d)||B1;return [n/g,d/g];}
function mas(a,b){return fr(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);}
function menos(a,b){return fr(a[0]*b[1]-b[0]*a[1],a[1]*b[1]);}
function por(a,b){return fr(a[0]*b[0],a[1]*b[1]);}
function entre(a,b){return fr(a[0]*b[1],a[1]*b[0]);}
function real(a){return Number(a[0])/Number(a[1])+0;}
function exacto(v){
  var p=String(v).split('e'),m=p[0].split('.'),dec=m[1]||'',ex=(p[1]?Number(p[1]):0)-dec.length;
  var n=BigInt(m[0]+dec);
  return ex>=0?fr(n*B10**BigInt(ex),B1):fr(n,B10**BigInt(-ex));
}
function det3(m){
  function c(i,j,k,l){return menos(por(m[1][i],m[2][j]),por(m[1][k],m[2][l]));}
  return mas(menos(por(m[0][0],c(1,2,2,1)),por(m[0][1],c(0,2,2,0))),por(m[0][2],c(0,1,1,0)));
}
function detalle(e){
  var v=[],i,j,k,x,n;
  for(i=0;i<12;i++){
    x=e[CAMPOS3[i]];
    if(x===''||x===null||x===undefined||typeof x==='boolean')return {error:CAMPOS3[i]};
    n=Number(x);
    if(!(isFinite(n)&&(n===0||(Math.abs(n)>=1e-9&&Math.abs(n)<=1e9))))return {error:CAMPOS3[i]};
    v.push(exacto(n));
  }
  var m=[v.slice(0,4),v.slice(4,8),v.slice(8,12)],cero=[B0,B1],uno=[B1,B1];
  var det=det3(m.map(function(f){return f.slice(0,3);}));
  var dets=[0,1,2].map(function(col){return det3(m.map(function(f){return [0,1,2].map(function(q){return q===col?f[3]:f[q];});}));});
  var R=m.map(function(f){return f.slice();}),piv=[],r=0,col,p,t;
  for(col=0;col<3;col++){
    p=-1;for(i=r;i<3;i++)if(R[i][col][0]!==B0){p=i;break;}
    if(p<0)continue;
    t=R[r];R[r]=R[p];R[p]=t;
    var pv=R[r][col];R[r]=R[r].map(function(q){return entre(q,pv);});
    for(i=0;i<3;i++)if(i!==r&&R[i][col][0]!==B0){
      var f=R[i][col];R[i]=R[i].map(function(q,h){return menos(q,por(f,R[r][h]));});
    }
    piv.push(col);r++;
  }
  var rango=r,amp=rango;
  for(i=rango;i<3;i++)if(R[i][3][0]!==B0){
    amp=rango+1;
    t=R[rango];R[rango]=R[i];R[i]=t;
    R[rango]=[cero,cero,cero,uno];
    for(k=0;k<3;k++)if(k!==rango)R[k]=R[k].slice(0,3).concat([cero]);
    break;
  }
  var libres=[0,1,2].filter(function(q){return piv.indexOf(q)<0;});
  var tipo,sx=null,sy=null,sz=null,param=null;
  if(amp>rango)tipo='sin_solucion';
  else if(rango===3){tipo='unica';sx=real(R[0][3]);sy=real(R[1][3]);sz=real(R[2][3]);}
  else{
    tipo='infinitas';param=[];
    for(j=0;j<3;j++){
      if(libres.indexOf(j)>=0)param.push([0,libres.map(function(q){return q===j?1:0;})]);
      else{i=piv.indexOf(j);param.push([real(R[i][3]),libres.map(function(q){return -real(R[i][q])+0;})]);}
    }
  }
  return {resultado:real(det),tipo:tipo,x:sx,y:sy,z:sz,det:real(det),det_x:real(dets[0]),det_y:real(dets[1]),det_z:real(dets[2]),
    rango:rango,rango_ampliado:amp,libres:tipo==='infinitas'?libres.length:0,param:param,
    reducida:R.map(function(f){return f.map(real);})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
