/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/razones_trigonometricas.py. */
function numTope(x,tope){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&Math.abs(v)<=tope)?v:NaN;
}
function vueltaG(g){var a=g%360;if(a<0)a+=360;a=Math.round(a*1e9)/1e9;return (a>=360||a===0)?0:a;}
function cero(v){return Math.abs(v)<1e-12?0:v;}
function detalle(e){
  var m=e.modo,u=e.unidad===undefined?'grados':e.unidad,s,c,g,r,a,k;
  if(m!=='razones'&&m!=='arcsen'&&m!=='arccos'&&m!=='arctan')return {error:'modo'};
  if(u!=='grados'&&u!=='rad')return {error:'unidad'};
  if(m==='razones'){
    var t=numTope(e.angulo,1e6);if(isNaN(t))return {error:'angulo'};
    if(u==='grados'){
      g=t;r=t*Math.PI/180;a=t%360;if(a<0)a+=360;
      if(a%90===0){k=Math.floor(a/90)%4;s=[0,1,0,-1][k];c=[1,0,-1,0][k];}
      else{s=Math.sin(a*Math.PI/180);c=Math.cos(a*Math.PI/180);}
    }else{g=t*180/Math.PI;r=t;s=Math.sin(t);c=Math.cos(t);}
    s=cero(s);c=cero(c);
    return {resultado:s,sen:s,cos:c,tan:c===0?null:s/c+0,grados:g,rad:r,vuelta:vueltaG(g),soluciones:null};
  }
  var campo=m==='arctan'?'valor':'valor_1',v=numTope(e.valor,1e9);
  if(isNaN(v)||(m!=='arctan'&&Math.abs(v)>1))return {error:campo};
  r=(m==='arcsen'?Math.asin(v):m==='arccos'?Math.acos(v):Math.atan(v))+0;
  g=r*180/Math.PI;
  var p=vueltaG(g),q=vueltaG(m==='arcsen'?180-g:m==='arccos'?-g:g+180);
  var sols=p===q?[p]:[Math.min(p,q),Math.max(p,q)];
  s=cero(Math.sin(r));c=cero(Math.cos(r));
  return {resultado:u==='grados'?g:r,sen:s,cos:c,tan:c===0?null:s/c+0,grados:g,rad:r,vuelta:p,soluciones:sols};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
