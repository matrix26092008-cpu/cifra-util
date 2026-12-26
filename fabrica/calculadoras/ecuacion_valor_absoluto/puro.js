/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/ecuacion_valor_absoluto.py */
function numIn(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return null;
  var v=Number(x);return isFinite(v)&&(v===0||(Math.abs(v)>=1e-6&&Math.abs(v)<=1e6))?v:null;
}
function detalle(e){
  var a=numIn(e.a);if(a===null)return {error:'a'};
  var b=numIn(e.b);if(b===null)return {error:'b'};
  var c=numIn(e.c);if(c===null)return {error:'c'};
  if(a===0)return {error:'a0'};
  var signo=e.signo===undefined?'eq':e.signo;
  if(['eq','lt','le','gt','ge'].indexOf(signo)<0)return {error:'signo'};
  var centro=-b/a+0,radio=c/Math.abs(a)+0,todo=[[null,null,false,false]],x1=null,x2=null,iv,forma,ig;
  if(c>0){
    var u=(-c-b)/a+0,v=(c-b)/a+0;x1=Math.min(u,v);x2=Math.max(u,v);
    if(signo==='eq'){iv=[[x1,x1,true,true],[x2,x2,true,true]];forma='dos_puntos';}
    else if(signo==='lt'||signo==='le'){ig=signo==='le';iv=[[x1,x2,ig,ig]];forma='segmento';}
    else{ig=signo==='ge';iv=[[null,x1,false,ig],[x2,null,ig,false]];forma='dos_semirrectas';}
  }else if(c===0){
    x1=x2=centro;
    if(signo==='eq'||signo==='le'){iv=[[centro,centro,true,true]];forma='punto';}
    else if(signo==='lt'){iv=[];forma='vacio';}
    else if(signo==='gt'){iv=[[null,centro,false,false],[centro,null,false,false]];forma='menos_punto';}
    else{iv=todo;forma='reales';}
  }else{
    var mayor=signo==='gt'||signo==='ge';iv=mayor?todo:[];forma=mayor?'reales':'vacio';
  }
  return {centro:centro,radio:c>=0?radio:null,x1:x1,x2:x2,forma:forma,n_intervalos:iv.length,intervalos:iv};
}
function calcular(e){var d=detalle(e);return d.error?null:d.n_intervalos;}
