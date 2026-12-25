/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/angulo_conversion.py. */
function numAng(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)?v+0:NaN;
}
function rAng(v,n){var f=Math.pow(10,n);return Math.floor(v*f+0.5)/f+0;}
function detalle(e){
  var de=e.de===undefined?'grados':String(e.de),grados,campo;
  if(['grados','rad','pirad','gon','gms'].indexOf(de)<0)return {error:'de'};
  if(de==='gms'){
    var g=numAng(e.g);if(isNaN(g)||g<0||g!==Math.floor(g)||g>1e6)return {error:'g'};
    var m=numAng(e.m);if(isNaN(m)||m<0||m>=60||m!==Math.floor(m))return {error:'m'};
    var s=numAng(e.s);if(isNaN(s)||s<0||s>=60)return {error:'s'};
    var signo=e.signo===undefined?'+':e.signo;
    if(signo!=='+'&&signo!=='-')return {error:'signo'};
    grados=g+m/60+s/3600;if(signo==='-')grados=-grados+0;
    campo='g';
  }else{
    var v=numAng(e.valor);if(isNaN(v))return {error:'valor'};
    campo='valor';
    grados=de==='grados'?v:de==='rad'?v*180/Math.PI:de==='pirad'?v*180:v*9/10;
  }
  if(!(Math.abs(grados)<=1e6))return {error:campo};
  var total=rAng(Math.abs(grados)*3600,4),gg=Math.floor(total/3600),mm=Math.floor((total-gg*3600)/60),ss=rAng(total-gg*3600-mm*60,4);
  var vuelta=grados%360;if(vuelta<0)vuelta+=360;
  if(vuelta>=360-1e-9||vuelta<1e-9)vuelta=0;
  return {grados:grados,rad:grados*Math.PI/180,pirad:grados/180,gon:grados*10/9,gms_g:gg,gms_m:mm,gms_s:ss,
    negativo:(grados<0&&total>0)?1:0,en_vuelta:vuelta};
}
function calcular(e){var d=detalle(e);return d.error?null:d.grados;}
