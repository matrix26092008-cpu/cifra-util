/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/condensador_carga.py. */
var UC_COND={f:1,mf:1e-3,uf:1e-6,nf:1e-9,pf:1e-12},UQ_COND={c:1,mc:1e-3,uc:1e-6,nc:1e-9,pc:1e-12};
function numCond(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var n=Number(x);return isFinite(n)&&n>0&&n<=1e9?n:NaN;
}
function detalle(e){
  var m=e.modo;if(['cv','qv','qc','serie','paralelo'].indexOf(m)<0)return {error:'modo'};
  var uc=e.uc===undefined?'uf':e.uc,uq=e.uq===undefined?'uc':e.uq;
  if(!UC_COND.hasOwnProperty(uc))return {error:'uc'};
  if(!UQ_COND.hasOwnProperty(uq))return {error:'uq'};
  var C,Q,V,extra={},i,falta=null;
  function leer(k){var x=numCond(e[k]);if(isNaN(x)&&!falta)falta=k;return x;}
  if(m==='cv'){C=leer('c')*UC_COND[uc];V=leer('v');Q=C*V;}
  else if(m==='qv'){Q=leer('q')*UQ_COND[uq];V=leer('v');C=Q/V;}
  else if(m==='qc'){Q=leer('q')*UQ_COND[uq];C=leer('c')*UC_COND[uc];V=Q/C;}
  else{
    if(['2','3','4'].indexOf(String(e.n))<0)return {error:'n'};
    var cs=[],s=0;for(i=1;i<=+e.n;i++)cs.push(leer('c'+i)*UC_COND[uc]);
    V=leer('v');
    for(i=0;i<cs.length;i++)s+=m==='paralelo'?cs[i]:1/cs[i];
    C=m==='paralelo'?s:1/s;Q=C*V;
    for(i=0;i<cs.length;i++){if(m==='serie')extra['u'+(i+1)]=Q/cs[i];else extra['q'+(i+1)+'_uc']=cs[i]*V*1e6;}
  }
  if(falta)return {error:falta};
  var r={c_uf:C*1e6,q_uc:Q*1e6,v:V,e_mj:0.5*Q*V*1e3},k;
  for(k in extra)r[k]=extra[k];
  r.resultado=r[m==='cv'?'q_uc':(m==='qc'?'v':'c_uf')];
  return r;
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
