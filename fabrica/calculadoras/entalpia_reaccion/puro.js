/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/entalpia_reaccion.py. */
function detalle(e){
  function num(x){if(typeof x==='boolean'||x===null||x===undefined||String(x).trim()==='')return NaN;var v=Number(x);return isFinite(v)?v:NaN;}
  var FILAS={f:[['r1','r2','r3'],['p1','p2','p3'],'h'],e:[['b1','b2','b3','b4'],['f1','f2','f3','f4'],'e']};
  var modo=e.modo===undefined?'f':e.modo;
  if(modo!=='f'&&modo!=='e')return {error:'modo'};
  var cfg=FILAS[modo],suf=cfg[2],s=[],i,j;
  for(i=0;i<2;i++){
    var total=0,usadas=0;
    for(j=0;j<cfg[i].length;j++){
      var f=cfg[i][j],cn=e[f+'n'];
      if(cn===undefined||cn===null||cn==='')continue;
      var n=num(cn);if(isNaN(n)||n<0||n>1e6)return {error:'coef'};
      if(n===0)continue;
      var v=num(e[f+suf]);
      if(isNaN(v)||Math.abs(v)>1e7||(modo==='e'&&v<=0))return {error:modo==='f'?'entalpia':'enlace'};
      total+=n*v;usadas++;
    }
    if(!usadas)return {error:'filas'};
    s.push(total);
  }
  var a=s[0],b=s[1],dh=modo==='f'?b-a:a-b;
  if(Math.abs(dh)<=1e-9*Math.max(Math.abs(a),Math.abs(b)))dh=0;
  return {resultado:dh,dh:dh,suma_a:a,suma_b:b,tipo:dh<0?1:(dh>0?2:0)};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
