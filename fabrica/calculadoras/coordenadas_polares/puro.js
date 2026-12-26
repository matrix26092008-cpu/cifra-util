/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/coordenadas_polares.py. */
function numCoord(v,tope){
  if(v===''||v===null||v===undefined||typeof v==='boolean')return null;
  v=Number(v);return isFinite(v)&&Math.abs(v)<=tope?v+0:null;
}
function detalle(e){
  var modo=e.modo===undefined?'polar':e.modo,unidad=e.unidad===undefined?'grados':e.unidad,x,y,r,rad,grados;
  if(modo!=='polar'&&modo!=='cartesianas')return {error:'modo'};
  if(unidad!=='grados'&&unidad!=='rad')return {error:'unidad'};
  if(modo==='polar'){
    x=numCoord(e.x,1e9);if(x===null)return {error:'x'};
    y=numCoord(e.y,1e9);if(y===null)return {error:'y'};
    r=Math.hypot(x,y);
    rad=r?Math.atan2(y,x):0;
    if(rad<=-Math.PI)rad=Math.PI;
    grados=rad*180/Math.PI;
  }else{
    r=numCoord(e.r,1e9);if(r===null||r<0)return {error:'r'};
    var a=numCoord(e.a,1e6);if(a===null)return {error:'a'};
    rad=unidad==='grados'?a*Math.PI/180:a;
    grados=unidad==='grados'?a:a*180/Math.PI;
    x=r*Math.cos(rad);y=r*Math.sin(rad);
    if(Math.abs(x)<=1e-9*r)x=0;
    if(Math.abs(y)<=1e-9*r)y=0;
  }
  var g=grados%360;if(g<0)g+=360;if(g>=360-1e-9)g=0;
  return {x:x,y:y,r:r,grados:grados,radianes:rad,grados_360:g+0,origen:r===0?1:0};
}
function calcular(e){var d=detalle(e);return d.error?null:((e.modo||'polar')==='polar'?d.r:d.x);}
