/* Cálculo puro (sin DOM). Misma lógica que fabrica/formulas/nota_acceso_universidad.py.
   RD 534/2024 (BOE-A-2024-11858): acceso = 0,6·Bachillerato + 0,4·prueba (art. 15.1); admisión = acceso + materias ponderadas más favorables (art. 22.3).
   Todo en enteros (milésimas): redondeo a la milésima, empate hacia arriba. */
var NMAT=4;
function vacio(x){return x===''||x===null||x===undefined;}
/* Texto o número con hasta 3 decimales a milésimas enteras; null si no vale o se sale del rango [0, max] */
function milesimas(v,max){
  if(typeof v==='boolean'||vacio(v))return null;
  var t=String(v).replace(',','.').replace(/^\s+|\s+$/g,''),m=/^(\d+)(?:\.(\d{1,3}))?$/.exec(t);
  if(!m)return null;
  var r=+m[1]*1000+(m[2]?+(m[2]+'00').slice(0,3):0);
  return r<=max*1000?r:null;
}
function detalle(e){
  var b=milesimas(e.nota_bachillerato,10),p=milesimas(e.nota_prueba,10);
  if(b===null)return {error:'nota_bachillerato'};
  if(p===null)return {error:'nota_prueba'};
  var k=vacio(e.materias_a_sumar)?NaN:Number(e.materias_a_sumar);
  if(typeof e.materias_a_sumar==='boolean'||Math.floor(k)!==k||k<1||k>NMAT)return {error:'materias_a_sumar'};
  var prods=[],i;
  for(i=1;i<=NMAT;i++){
    var n=e['nota_'+i],w=e['pond_'+i],vn=vacio(n),vw=vacio(w);
    if(vn&&vw)continue;
    if(vn||milesimas(n,10)===null)return {error:'nota_'+i};
    if(vw||milesimas(w,1)===null)return {error:'pond_'+i};
    prods.push([milesimas(n,10)*milesimas(w,1),i]);
  }
  prods.sort(function(x,y){return y[0]-x[0]||x[1]-y[1];});
  var usadas=prods.slice(0,k),suma=0;
  usadas.forEach(function(t){suma+=t[0];});
  var acceso=Math.floor((6*b+4*p+5)/10),admision=Math.floor((acceso*1000+suma+500)/1000),pv=p>=4000?1:0;
  return {nota_acceso:acceso/1000,nota_admision:admision/1000,suma_ponderadas:Math.floor((suma+500)/1000)/1000,
    aporte_bachillerato:6*b/10000,aporte_prueba:4*p/10000,prueba_valida:pv,requisitos:pv&&acceso>=5000?1:0,
    materias_usadas:usadas.length,materias:usadas.map(function(t){return {n:t[1],producto:t[0]/1000000};})};
}
function calcular(e){var d=detalle(e);return d.error?null:d.nota_admision;}
