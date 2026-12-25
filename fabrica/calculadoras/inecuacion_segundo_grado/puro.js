/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/inecuacion_segundo_grado.py */
function numIn(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return isFinite(v)&&(v===0||(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))?v:null;
}
function detalle(e){
  var a=numIn(e.a);if(a===null)return {error:'a'};
  var b=numIn(e.b);if(b===null)return {error:'b'};
  var c=numIn(e.c);if(c===null)return {error:'c'};
  var signo=e.signo===undefined?'le':e.signo;
  if(['lt','le','gt','ge'].indexOf(signo)<0)return {error:'signo'};
  var positivo=signo==='gt'||signo==='ge',igual=signo==='le'||signo==='ge',D=null,x1=null,x2=null,iv,forma,grado;
  if(a===0){
    if(b===0)return {error:'ab'};
    grado=1;x1=-c/b+0;forma='semirrecta';
    iv=positivo===(b>0)?[[x1,null,igual,false]]:[[null,x1,false,igual]];
  }else{
    grado=2;D=b*b-4*a*c;
    if(Math.abs(D)<=1e-12*Math.max(b*b,Math.abs(4*a*c)))D=0;
    var fuera=(a>0)===positivo,todo=[[null,null,false,false]];
    if(D>0){
      var r=Math.sqrt(D),q=-(b+(b<0?-r:r))/2,u=q/a+0,v=c/q+0;x1=Math.min(u,v);x2=Math.max(u,v);
      if(fuera){iv=[[null,x1,false,igual],[x2,null,igual,false]];forma='dos_semirrectas';}
      else{iv=[[x1,x2,igual,igual]];forma='segmento';}
    }else if(D===0){
      x1=x2=-b/(2*a)+0;
      if(fuera&&igual){iv=todo;forma='reales';}
      else if(fuera){iv=[[null,x1,false,false],[x1,null,false,false]];forma='menos_punto';}
      else if(igual){iv=[[x1,x1,true,true]];forma='punto';}
      else{iv=[];forma='vacio';}
    }else{iv=fuera?todo:[];forma=fuera?'reales':'vacio';}
  }
  return {grado:grado,discriminante:D,x1:x1,x2:x2,forma:forma,n_intervalos:iv.length,intervalos:iv};
}
function calcular(e){var d=detalle(e);return d.error?null:d.n_intervalos;}
