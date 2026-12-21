/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/operaciones_fracciones.py */
function entTf(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return isFinite(v)&&Math.floor(v)===v&&Math.abs(v)<=1000000?v:NaN;
}
function mcdTf(a,b){a=Math.abs(a);b=Math.abs(b);while(b){var t=a%b;a=b;b=t;}return a;}
function detalle(e){
  var ops=['simplificar','sumar','restar','multiplicar','dividir'];
  if(ops.indexOf(e.operacion)<0)return {error:'operacion'};
  var n1=entTf(e.n1);if(isNaN(n1))return {error:'n1'};
  var d1=entTf(e.d1);if(isNaN(d1)||d1===0)return {error:'d1'};
  var num,den,n2,d2;
  if(e.operacion==='simplificar'){num=n1;den=d1;}
  else{
    n2=entTf(e.n2);if(isNaN(n2))return {error:'n2'};
    d2=entTf(e.d2);if(isNaN(d2)||d2===0)return {error:'d2'};
    if(e.operacion==='sumar'){num=n1*d2+n2*d1;den=d1*d2;}
    else if(e.operacion==='restar'){num=n1*d2-n2*d1;den=d1*d2;}
    else if(e.operacion==='multiplicar'){num=n1*n2;den=d1*d2;}
    else{if(n2===0)return {error:'n2_div'};num=n1*d2;den=d1*n2;}
  }
  if(den<0){num=-num;den=-den;}
  var m=mcdTf(num,den),sn=num/m,sd=den/m;
  if(sn===0)sn=0;
  return {numerador:sn,denominador:sd,mcd:m,sin_simplificar_num:num,sin_simplificar_den:den,decimal:sn/sd,
    entero:Math.floor(Math.abs(sn)/sd)*(sn>=0?1:-1),resto:Math.abs(sn)%sd,es_entero:sd===1};
}
function calcular(e){var d=detalle(e);return d.error?null:d.decimal;}
