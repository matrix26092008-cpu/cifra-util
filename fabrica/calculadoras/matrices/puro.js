/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/matrices.py. */
function numMat(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.abs(v)<=1e6?v:NaN;
}
function detalle(e){
  var n=numMat(e.n);if(n!==2&&n!==3)return {error:'n'};
  var m=[],i,j;
  for(i=0;i<n;i++){m.push([]);for(j=0;j<n;j++){var v=numMat(e['a'+(i+1)+(j+1)]);if(isNaN(v))return {error:'celda'};m[i].push(v);}}
  var adj,t;
  if(n===2){
    adj=[[m[1][1],-m[0][1]],[-m[1][0],m[0][0]]];
    t=[m[0][0]*m[1][1],-m[0][1]*m[1][0]];
  }else{
    var cof=function(i,j){var f1=(i+1)%3,f2=(i+2)%3,c1=(j+1)%3,c2=(j+2)%3;return m[f1][c1]*m[f2][c2]-m[f1][c2]*m[f2][c1];};
    adj=[0,1,2].map(function(i){return [0,1,2].map(function(j){return cof(j,i);});});
    t=[0,1,2].map(function(j){return m[0][j]*adj[j][0];});
  }
  var det=0,esc=0;
  for(j=0;j<t.length;j++){det+=t[j];esc+=Math.abs(t[j]);}
  if(Math.abs(det)<=1e-12*esc)det=0;
  var r={resultado:det,det:det,invertible:det!==0?1:0};
  if(det!==0)for(i=0;i<n;i++)for(j=0;j<n;j++)r['i'+(i+1)+(j+1)]=adj[i][j]/det+0;
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
