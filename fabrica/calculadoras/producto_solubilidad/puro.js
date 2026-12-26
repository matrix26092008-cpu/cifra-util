/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/producto_solubilidad.py. */
function numPs(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)?n:NaN;
}
function cientificaPs(x){
  var e=Math.floor(Math.log10(x)),c=x/Math.pow(10,e);
  if(c>=10-1e-6){e+=1;c=x/Math.pow(10,e);}
  return [c,e];
}
function detalle(e){
  var modo=e.modo,m,n,coef,exp,mm=0,x,s,kps;
  if(modo!=='kps'&&modo!=='s')return {error:'modo'};
  m=numPs(e.m);if(isNaN(m)||m!==Math.floor(m)||m<1||m>4)return {error:'m'};
  n=numPs(e.n);if(isNaN(n)||n!==Math.floor(n)||n<1||n>4)return {error:'n'};
  coef=numPs(e.coef);if(isNaN(coef)||coef<=0||coef>=1000)return {error:'coef'};
  exp=numPs(e.exponente);if(isNaN(exp)||exp!==Math.floor(exp)||exp<-80||exp>3)return {error:'exponente'};
  if(e.masa_molar!==undefined&&e.masa_molar!==null&&e.masa_molar!==''){mm=numPs(e.masa_molar);if(isNaN(mm)||mm<0||mm>10000)return {error:'masa_molar'};}
  x=coef*Math.pow(10,exp);
  if(modo==='kps'){kps=x;s=Math.pow(x/(Math.pow(m,m)*Math.pow(n,n)),1/(m+n));}
  else{s=x;kps=Math.pow(m*x,m)*Math.pow(n*x,n);}
  if(!(kps>1e-300&&s>0&&isFinite(kps)&&s<=1000))return {error:'rango'};
  var ps=-Math.log10(s),pkps=-Math.log10(kps),a=cientificaPs(s),b=cientificaPs(kps);
  return {resultado:modo==='kps'?ps:pkps,s:s,kps:kps,ps:ps,pkps:pkps,s_coef:a[0],s_exp:a[1],kps_coef:b[0],kps_exp:b[1],cation:m*s,anion:n*s,gramos_litro:mm>0?s*mm:null};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
