/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/escala_plano_mapa.py. */
function posEs(x){
  if(x===''||x===null||x===undefined||typeof x==='boolean')return NaN;
  var v=Number(x);return (isFinite(v)&&v>0&&v<=1e9)?v:NaN;
}
function detalle(e){
  var m=e.modo,s=(e.sistema===undefined||e.sistema===null)?'metrico':e.sistema;
  if(['real','plano','escala'].indexOf(m)<0)return {error:'modo'};
  var f=s==='metrico'?100:s==='imperial'?12:0;if(!f)return {error:'sistema'};
  var p,n,l,r;
  if(m==='real'){
    p=posEs(e.plano);if(isNaN(p))return {error:'plano'};
    n=posEs(e.escala);if(isNaN(n))return {error:'escala'};
    l=p*n/f;r=l;
  }else if(m==='plano'){
    l=posEs(e.real);if(isNaN(l))return {error:'real'};
    n=posEs(e.escala);if(isNaN(n))return {error:'escala'};
    p=l*f/n;r=p;
  }else{
    p=posEs(e.plano);if(isNaN(p))return {error:'plano'};
    l=posEs(e.real);if(isNaN(l))return {error:'real'};
    n=l*f/p;r=n;
  }
  return {resultado:r,plano:p,escala:n,real:l};
}
function calcular(e){var d=detalle(e);return d.error?null:d.resultado;}
